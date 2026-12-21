# A rapidly decreasing harmonic wedge solution, with two independent corrected readings

We give an auxiliary harmonic function \(W\) even in the mirror variable, and compute the gain of its **actual angular differential** under the radial correction (L3) of **../mt-20261221/lattice.md**. Here \(W\) is a test function. The estimates do not assert that a material has been changed or that all earlier constraints admit a simultaneous nonlinear correction.

## 1. Coordinates and the two generators

Use \(t=(a+u)/\sqrt2,\ x=(u-a)/\sqrt2\), and \(s\) orthogonal to them. Thus \(a,u\ge-2\) gives \(t\ge |x|-2\sqrt2\). Write
\[
          \Omega=a\partial_u-u\partial_a=t\partial_x-x\partial_t,
       \qquad D=\Omega(\Omega^2+1)(\Omega^2+4).
\]
Take any fixed \(\mu>0\), and set
\[
     \ell(r)=\log(e+r),\quad
     \Psi_\mu(r)=r^2/\ell(r)^\mu,\quad
     V_\mu(r)=r/\ell(r)^\mu,\qquad r\ge0 .
\]
The directions for the observations are \((t,x,s)=\rho(c,0,d)\) with \(c=\cos\lambda,\ d=\sin\lambda,\ 0\le\lambda\le\pi/12\). All constants will be uniform in this range, in particular at \(d=0\) and along the entire list of directions in (J1) of **../mt-cost-20261221/cost6-joint.md**. Fix a new pair \(\rho_i,\rho_i+\Delta\), \(0<\Delta\le1\), and write \(t_i=c\rho_i\).

Define, for \(j\ge2\),
\[
 \begin{split}
      r_j^2&=j\log^{1+\mu}(e+j),\\
      f(z)&=\prod_{j\ge2}
          (1-e^{i\pi/3} z^2/r_j^2)(1-e^{-i\pi/3} z^2/r_j^2),\\
      h(t)&=(t+C_0)^2/[\operatorname{Log}(t+C_0)]^\mu,\\
      G_0(t,s)&=e^{-A h(t)} f(s),\qquad
      G_1(t,s)=(t-t_i)G_0(t,s).
 \end{split}                                                       \tag{Y1}
\]
Use principal logarithms and real values on the positive real axis. The positive constants \(C_0,A\) are sufficiently large depending on \(\mu\) only, and \(A\) can be increased further. The functions \(f,G_0\) require no translation to a moving axial center. In particular \(G_0>0\) on our whole real wedge.

For \(j=0,1\) use the normalized spherical mean and set
\[
              W_j(t,x,s)=
          -\partial_x\!\left[x\,\operatorname{avg}_{\omega\in S^2}
              G_j(t+i x\omega_1,s+i x\omega_2)\right].           \tag{Y2}
\]
The leading minus sign fixes the sign of \(\partial_x D W_0\). Let \(R=(t^2+x^2+s^2)^{1/2}\). These functions are real, even in \(x\) and harmonic in an open neighborhood of \(a,u\ge-2\). For every multi-index \(\alpha\) they obey
\[
 \begin{split}
   |\partial^\alpha W_j|+|\partial^\alpha D W_j|
      &\le C_\alpha(1+t_i)^j e^{-c_1\Psi_{\mu+1}(R)}
                              &&(a,u\ge-2),\\
      &\le C_{\alpha,\eta}(1+t_i)^j e^{-c_\eta\Psi_\mu(R)}
                              &&(a,u\ge-2,\ |x|\le(1-\eta)t),
 \end{split}                                                       \tag{Y3}
\]
for \(0<\eta<1\). This includes shifted faces; the exterior decay of the whole wedge loses just one logarithm compared with the interior.

## 2. The entire factor with a controlled real logarithm

The product for \(f\) converges normally by \(\sum_j r_j^{-2}<\infty\). On the real axis each pair is \(1-v+v^2>0\), \(v=s^2/r_j^2\). The following estimates will be used:
\[
 \begin{split}
   |f(p+i q)|&\le C\exp[-c_2\Psi_\mu(|p|)+C_2\Psi_\mu(|q|)],\\
   -C(1+\Psi_\mu(|s|))&\le \log f(s)\le C-c_2\Psi_\mu(|s|),\\
   (\log f)'(s)&<0\quad(s\text{ sufficiently large and positive}),\\
   |(\log f)^{(k)}(s)|&\le C_k(1+|s|)^{2-k}/\ell(|s|)^\mu
                                               \qquad (k\ge1).
 \end{split}                                                       \tag{Y4}
\]
Here \(p,q,s\) in these estimates are real. We supply details because mere decay of \(f\) on the real axis would permit disruptive zeros near the observation points.

For \(T\) large let \(J=\max\{j:r_j<4T\}\), \(b_T=\sum_{j>J}r_j^{-2}\). Then
\[
        J\asymp T^2/\ell(T)^{1+\mu},\qquad b_T\asymp\ell(T)^{-\mu},
            \qquad T^4\sum_{j>J}r_j^{-4}
                             \le C T^2/\ell(T)^{1+\mu}.
\]
The first assertion follows by substituting constant multiples of \(T^2/\ell(T)^{1+\mu}\) in \(j\log^{1+\mu}(e+j)\). The second follows by the integral test, and the third by \(\sum_{j>J}j^{-2}\le C/J\) and the lower bound on \(\log(e+j)\). For \(|z|\le2T\) the tail of the log product is
\[
                -z^2 b_T + O(T^2/\ell(T)^{1+\mu}),              \tag{Y5}
\]
using the two power series at zero and \(2\cos(\pi/3)=1\). The preceding terms contribute to the upper log modulus at most \(C T^2/\ell(T)^{1+\mu}\). Indeed
\[
   \sum_{2\le j\le J}\log(1+4T^2/r_j^2)\le C J .
\]
For \(j\le T\) use \(O(T\log T)\); for \(j>T\) use \(4T^2/r_j^2\le C J/j\) and sum the logarithms by \(J!\ge (J/e)^J\). On a fixed small complex disk \(|z-T|\le c_3 T\) the factors have arguments of \(e^{\pm i\pi/3}z^2\) separated from zero. Their moduli are therefore bounded below by \(c(1+|z|^2/r_j^2)\); each logarithm can use the principal branch with bounded imaginary part. On this disk the same \(CJ\) bounds the absolute log contribution of all preceding terms. Taking the real logarithm at \(T\) and applying Cauchy estimates for the logarithm on the disk proves the last three assertions of (Y4), since the derivative main term is \(-2T b_T\). Evenness and compactness handle the negative and bounded real ranges.

For the first assertion take \(T=|z|\) large. By (Y5) the upper log modulus is at most
\(-b_T(p^2-q^2)+C T^2/\ell(T)^{1+\mu}\). If \(|q|\le |p|/2\) this is bounded by \(-c\Psi_\mu(|p|)\), and otherwise \(T\le\sqrt5\,|q|\), so it is bounded by \(C\Psi_\mu(|q|)\) and \(\Psi_\mu(|p|)\le C'\Psi_\mu(|q|)\). This proves the joint estimate, after adjusting constants on bounded sets.

## 3. Harmonicity and decay on the shifted wedge

For \(\omega\in S^2\) put \(T=t+C_0\), \(w=T+i x\omega_1\) at the real point. We may also vary \(t,x,s\) in fixed sufficiently small complex disks about their real values. In these disks \(w=T+i x\omega_1+O(1)\). Taking \(C_0\) large, \(T\) is positive and \(|x|\le T-C_0+2\sqrt2\). Thus \(|\arg w|\le\pi/4,\ |w|\asymp T\), and
\[
    \Re\frac{w^2}{(\operatorname{Log} w)^\mu}
       \ge c_4\left(\frac{T^2-x^2\omega_1^2}{\ell(T)^\mu}
                          +\frac{T^2}{\ell(T)^{1+\mu}}\right) .  \tag{Y6}
\]
In fact at \(\theta=|\arg w|\) the cosine of its argument is
\(\cos(2\theta-\mu\arctan(\theta/\log |w|))\). For large \(T\) it is at least \(\cos(2\theta)\) and at least \(c_\mu/\ell(T)\), by splitting at \(\theta=\pi/8\). The possible \(O(T)\) error in \(\Re w^2\) under the complex perturbations is absorbed by the second term of (Y6).

By (Y4), the axial factor on the same disks has upper log modulus
\[
                    C-c_5\Psi_\mu(|s|)
                                     +C_5\Psi_\mu(|x\omega_2|).
\]
The bounded perturbations have been absorbed by comparison of these functions at arguments differing by \(O(1)\). If \(|x\omega_2|\ge\sqrt T\) the last term is at most \(C x^2\omega_2^2/\ell(T)^\mu\), with \(x^2\omega_2^2\le T^2-x^2\omega_1^2\). Otherwise it is \(O(T)\). Thus a fixed large \(A\) in (Y1) leaves a negative multiple of both terms in (Y6) as well as of \(\Psi_\mu(|s|)\). These estimates give the exponent in the first line of (Y3), since \(R\le C(T+|s|)\). In the interior cone the first term in (Y6) is at least \(c_\eta\Psi_\mu(T)\), giving the second line. The polynomial factors from \(t-t_i,\ x\) and \(D\) can be absorbed into the exponents with the factor \((1+t_i)^j\). Fixed-disk Cauchy bounds give all the asserted derivatives. The same proof works uniformly for \(A\) in a fixed compact interval above the required threshold.

For small \(x\), the spherical mean before the outside derivative in (Y2), including the factor \(x\), has expansion
\[
     \sum_{l\ge0}\frac{(-1)^l x^{2l+1}}{(2l+1)!}
                         (\partial_t^2+\partial_s^2)^l G_j(t,s).
\]
Indeed the average of the \(2l\)-th power of a linear form on the unit sphere is its squared coefficient length to the power \(l\) divided by \(2l+1\), by rotation and the uniform one-coordinate marginal. Odd powers vanish. This proves the expansion by commuting partial derivatives. Hence \(W_j\) is harmonic and even near \(x=0\); the integral formula is analytic in a connected neighborhood of the wedge by the uniform margins above, so those identities persist. Reality follows by conjugation of the integrand followed by \(\omega\mapsto-\omega\). In particular
\[
           \partial_x^{2l} W_j(t,0,s)
                 =(-1)^{l+1}(\partial_t^2+\partial_s^2)^lG_j(t,s),
       \qquad  \partial_x^{2l+1} W_j(t,0,s)=0.                  \tag{Y7}
\]

## 4. Two independent readings after the angular operation

Define the static readings
\[
               F_j(\rho)=\partial_x D W_j(c\rho,0,d\rho),
          \qquad P_\rho=\Psi_\mu(\rho),\qquad V_\rho=V_\mu(\rho).
\]
For large \(\rho\), uniformly in the directions and \(t_i\),
\[
 \begin{split}
     F_0(\rho)&\asymp \rho^5 V_\rho^6 G_0(c\rho,d\rho)>0,\\
     -C V_\rho &\le (\log F_0)'(\rho)\le -c_6 V_\rho,
                        \qquad |(\log F_0)''(\rho)|\le C,\\
     \frac{F_1(\rho)}{F_0(\rho)}&=c\rho-t_i+b(\rho),\\
           |b(\rho)|&\le C/V_\rho,\qquad
                     |b'(\rho)|+|b''(\rho)|\le C/V_\rho^2 .
 \end{split}                                                       \tag{Y8}
\]
In particular \(e^{-C P_\rho}\le F_0(\rho)\le e^{-c_7 P_\rho}\).

To verify these formulas put \(G=G_0,\ g=\log G,\ \Delta_\parallel=\partial_t^2+\partial_s^2\). The trace operator induced on \(G\) by (Y2) is
\[
       \mathcal B G= t^5\Delta_\parallel^3 G
          +\sum_{l=1}^{5} t^{l-1} B_l(\partial_t,\partial_s)G ,
                                                                    \tag{Y9}
\]
where each \(B_l\) is a constant-coefficient homogeneous polynomial of degree \(l\) or zero. Indeed in \(\partial_x D\) the coefficients of derivatives of order \(l\) are homogeneous of degree \(l-1\) in \(t,x\), and at \(x=0\) the only top derivative is \(t^5\partial_x^6\). Formula (Y7) gives its stated sign and replaces all other even normal derivatives, while odd ones vanish. This verifies (Y9) including the fact that the lower order terms cannot affect the leading sign.

On the real ray \(\partial_t g=-A h'(t)\asymp -V_\rho\) in the sense of negative upper and lower constant multiples, and \(|\partial_s g|\le C V_\rho\) by (Y4). All fixed derivatives of order at least two are uniformly bounded, by (Y4) and the explicit \(h\), since \(t\asymp\rho\). In particular for a derivative of order \(l\), division by \(G\) gives the product of its \(l\) corresponding first derivatives of \(g\) plus terms bounded by \(C(1+V_\rho)^{l-2}\) for \(l\ge2\). This follows by differentiating the exponential, grouping by partitions of the derivative indices. Upon one or two additional differentiations of the **quotient** along the ray, each term with first derivatives loses at least one such first-derivative factor, and terms without them remain bounded. Thus those two derivatives of the quotient are bounded by \(C(1+V_\rho)^{l-1}\) for \(l\ge1\).

By (Y9), \(F_0/G=t^5|\nabla g|^6(1+O(V_\rho^{-2}))\), since \(t\gtrsim V_\rho\). Its first and second ray derivatives are \(O(\rho^5 V_\rho^5)\) by the quotient bounds. The derivative of \(g\) along the ray is \(c\,\partial_t g+d\,\partial_s g\). The second summand is nonpositive for sufficiently large \(s\) and bounded otherwise. This proves both assertions for \(\log F_0\). Next
\[
               b(\rho)=\frac{[\mathcal B,t]G/G}{\mathcal B G/G}
                                         \bigg|_{(t,s)=(c\rho,d\rho)} .
\]
The commutator has order at most five, with coefficients of derivative order \(l\) bounded by \(C t^l\) for \(0\le l\le5\). Thus the numerator is \(O(\rho^5 V_\rho^5)\), and its first two ray derivatives are \(O(\rho^5 V_\rho^4)\), also for the order-zero term. The quotient rule now gives the bounds for \(b,b',b''\) in (Y8).

## 5. Exact Volterra term and a two-node inverse

Take any bounded real parameter \(|k_*|\le K_*\), including \(k_*=r\delta\) when both factors form the physical scaled wave number. Use exactly the kernel in (L3) and the reading transform in (J8):
\[
 \begin{split}
     L_\rho(v)&=\sum_{p\ge1}
       \frac{(-k_*^2/(4\rho^2))^p}{p!(p-1)!}
                         v^{3/2}(1-v)^{p-1},\\
     \mathcal V F(\rho)&=F(\rho)+
                  \int_0^1 L_\rho(v)v^{-3} F(\rho/v)\,dv,\qquad
     q_j(\rho)=\rho^3\mathcal V F_j(\rho).
 \end{split}                                                       \tag{Y10}
\]
A common nonzero constant such as \(1/2\) in the pairing (J8) multiplies each column and changes the inverse by its reciprocal. The estimates concern the stated transform and do not replace any physical pairing by a static one.

For \(w=1/v\) put \(K_\rho(w)=w L_\rho(1/w)\) and \(E_\rho(w)=F_0(\rho w)/F_0(\rho)\). For \(\rho\) sufficiently large and \(w\ge1\),
\[
 \begin{split}
  |\partial_\rho^l K_\rho(w)|
        &\le C_l k_*^2\,\rho^{-2-l} w^{-1/2}\quad(l\ge0),\\
  0<E_\rho(w)&\le e^{-c_8 P_\rho(w-1)},\\
      |\partial_\rho E_\rho(w)|
        &\le C\rho w(w-1)e^{-c_8 P_\rho(w-1)} .
 \end{split}                                                       \tag{Y11}
\]
The first estimate follows by absolute summation in (Y10), since differentiation only introduces fixed powers of the summation index with extra inverse powers of \(\rho\). For the second integrate (Y8), using that \(V_\rho\) is eventually increasing. For the third use
\(w(\log F_0)'(\rho w)-(\log F_0)'(\rho)\), split off the factor \(w-1\), and use the second derivative bound. For every fixed \(l,k\ge0\),
\[
       \int_1^\infty w^l(w-1)^k e^{-c_8 P_\rho(w-1)}dw
                                           \le C_{l,k}P_\rho^{-1-k}
\]
by substitution, in the range \(P_\rho\ge1\).

Let \(R_1=F_1/F_0\), and write
\[
       e_0=\int_1^\infty K_\rho(w) E_\rho(w)\,dw,\qquad
       e_1=\int_1^\infty K_\rho(w) E_\rho(w)
                                      [R_1(\rho w)-R_1(\rho)]\,dw .
\]
Then
\[
 \begin{split}
 |e_0|&\le C k_*^2\rho^{-2}P_\rho^{-1},&
 |e_0'|&\le C k_*^2\rho^{-2}P_\rho^{-1}V_\rho^{-1},\\
 |e_1|+|e_1'|&\le C k_*^2\rho^{-1}P_\rho^{-2},\\
   q_0&=\rho^3 F_0(1+e_0),&
   \frac{q_1}{q_0}&=R_1+\frac{e_1}{1+e_0}.
 \end{split}                                                       \tag{Y12}
\]
Indeed the bracket has modulus at most \(C\rho(w-1)\) by (Y8). Its derivative has modulus at most \(C\rho w(w-1)\) by bounded \(R_1',R_1''\). When the derivative hits \(E_\rho\), the extra factor is \(C\rho w(w-1)\); its integrated cost relative to the same majorant without it is \(O(\rho/P_\rho)=O(1/V_\rho)\). This proves the estimates and also justifies differentiation by local domination for every sufficiently large radius. The additive constant \(-t_i\) disappears from the bracket exactly.

In particular \(q_0(\rho)>0\), it is decreasing for large \(\rho\), and
\[
    e^{-C P_\rho}\le q_0(\rho)\le e^{-c_9 P_\rho},\qquad
    \left(\frac{q_1}{q_0}\right)'=c+O(V_\rho^{-2}) .
\]
The logarithmic derivative of \(q_0\) is \(O(V_\rho)\). For \(\rho=\rho_i\) and \(0<\Delta\le1\) the two-by-two matrix taking column coefficients to the value and forward difference quotient has determinant
\[
   q_0(\rho)q_0(\rho+\Delta)
       \frac{(q_1/q_0)(\rho+\Delta)-(q_1/q_0)(\rho)}{\Delta}
              \ \ge\ (\cos(\pi/12)/2)\,q_0(\rho)q_0(\rho+\Delta).
                                                                    \tag{Y13}
\]
Its entries are bounded by \(C(1+V_\rho)q_0(\rho)\), by the mean-value theorem and \(t_i=c\rho_i\). Hence its inverse has norm at most
\[
                \frac{C(1+V_\rho)}{q_0(\rho+\Delta)}
                                           \le e^{C P_\rho}.
\]
There is no inverse separation cost for the difference quotient data, including in the derivative limit. The bound is uniform in \(|k_*|\le K_*\). If \(\Delta V_\rho\le C_*\), the two positive values of \(q_0\) are comparable with constants depending on \(C_*\).


## 6. A block of up to a constant times \(\Psi_\mu(T)\) nodes

We extend the preceding gain to many points in one direction. A rational factor common to the block prevents growth of the polynomial basis on the unbounded wedge. All estimates from this section onward are uniform in the number of points in the specified range.

**Claim.** Fix \(\mu,A,C_0,K_*\) as above. For all sufficiently large \(T\) let
\[
       T\le z_0<z_1<\cdots<z_{K-1}\le T+D_0,\qquad
       0<D_0\le\delta_1 T,\qquad
       1\le K\le\epsilon_1 P_T,\quad P_T=\Psi_\mu(T).             \tag{Y14}
\]
Here \(z_j\) are real radii on the same direction \((c,0,d)\). Positive constants \(\delta_1,\epsilon_1\) depend on the fixed parameters and can be reduced arbitrarily. There is a \(K\)-dimensional family of even harmonic tests as in (Y2) satisfying (Y3) at cost \(\exp(C P_T)\) per unit of normalized Newton data on the exact readings (Y10). If the nodes occur in ordered pairs, with intrapair separation at least \(c_* T^{-2}\) and separation of successive pairs at least \(c_* T/K\) for some fixed \(c_*>0\), then the cost per unit of the original \(K\) **values** is also \(\exp(C P_T)\). The constant can depend on \(c_*\). The construction also covers arbitrary finite fixed numbers of adjacent or arbitrarily close nodes with divided-difference data. Section 9 makes the correction simultaneous with earlier blocks.

Choose \(H=\delta T\) with \(\delta>0\) small and fixed below. Take \(\delta_1\le\delta/(16e)\). Use the ordered Newton basis and coefficient norm
\[
  N_j(\zeta)=\prod_{i=0}^{j-1}\frac{\zeta-z_i}{H},\qquad
      p(\zeta)=\sum_{j=0}^{K-1}p_jN_j(\zeta),\qquad
                        \|p\|_{\rm N}=\sum_j|p_j|.
\]
For arbitrary scalar data \(f(z_i)\) put \((\mathbf d f)_j=H^j f[z_0,\ldots,z_j]\), with brackets denoting ordinary divided differences. These are exactly the coefficients of the interpolating polynomial in the chosen basis. Set
\[
 \begin{split}
     G_{T,p}(t,s)&=G_0(t,s)\,(1+t/(cT))^{-K}p(t/c),\\
     W_{T,p}&=-\partial_x\left[x\,\operatorname{avg}_{\omega\in S^2}
                     G_{T,p}(t+i x\omega_1,s+i x\omega_2)\right],\\
     F_{T,p}(\rho)&=\partial_x D W_{T,p}(c\rho,0,d\rho),\qquad
             q_{T,p}(\rho)=\rho^3\mathcal V F_{T,p}(\rho).
 \end{split}                                                       \tag{Y15}
\]
For a constant polynomial \(p=1\) the subscript \(T,1\) refers to this common envelope, not to the second column of (Y1).

On the fixed complex disks in §3 we have
\[
       |1+(t+i x\omega_1)/(cT)|\ge c'(1+|t+i x\omega_1|/T)
\]
for large \(T\); the real part of the numerator variable is bounded below by a fixed negative constant. Each Newton factor is at most \(C_\delta(1+|t+i x\omega_1|/T)\). The inverse power of degree \(K\) therefore bounds the product by \(e^{C_\delta K}\|p\|_{\rm N}\) throughout the unbounded wedge, even at \(|x|\) close to \(t+2\sqrt2\). The proof of (Y3) applies to (Y15) with the factor \((1+t_i)^j\) replaced by \(e^{C_\delta K}\|p\|_{\rm N}\). This is the reason for the extra rational factor.

### The complex bounds used on a proportional disk

We record estimates for \(z\) in a fixed small sector \(|\arg z|\le\delta_2\), \(|z|\ge T/2\). Decrease \(\delta_2>0\) as needed, independently of \(T,K,c,d\), and then choose \(\delta\) small enough that \(|z-T|\le2H\) lies there. For \(K\le P_T\) and \(T\) large, \(F_{T,1}\) has no zeros in the sector, and
\[
 \begin{split}
     F_{T,p}(z)/F_{T,1}(z)
            &=p(z)+\sum_{r=1}^{6} b_r(z)p^{(r)}(z),\qquad
                 |b_r(z)|\le C_r V_{|z|}^{-r},\\
     |F_{T,1}(wz)/F_{T,1}(z)|
            &\le \exp[-c_{10} P_T(w-1)]\qquad(w\ge1),\\
   \sup_{|z-T|\le2H}
              |1/(z^3 F_{T,1}(z))|&\le e^{C P_T}.
 \end{split}                                                       \tag{Y16}
\]
Here \(V_T=T/\ell(T)^\mu\) as above. We give the details to ensure the nonvanishing and the cost do not depend on the block size.

Write \(g=\log G_{T,1}\), using consistent branches about the positive real ray. The derivatives of \(\log f\) on a small sector about that ray satisfy the same size bounds as in (Y4). Indeed the logarithmic disk estimate following (Y5) and Cauchy estimates on smaller disks give those bounds for large argument, and at bounded arguments the sector is disjoint from the zeros, all of which lie on rays making angle at least \(\pi/6\) with the positive axis. This includes \(d=0\) by regularity at zero. For \(t=c z,s=d z\), the added \(-K\log(1+t/(cT))\) in \(g\) has derivatives of order \(l\ge1\) bounded by \(C_l K/(T+|z|)^l\), hence at most \(C_l |z|^{2-l}/\ell(|z|)^\mu\) for \(|z|\ge T/2\). The same bounds hold for the \(t\)-derivatives of \(-A h\) by its explicit formula. Thus first derivatives of \(g\) are \(O(V_{|z|})\), all higher fixed derivatives are bounded, and their values \(g_t,g_s\) differ from the corresponding real values at \((c|z|,d|z|)\) by at most \(C|\arg z|V_{|z|}\). For the last assertion integrate the second derivatives along an arc of constant modulus; in the \(s\) variable use \(d|z|/\ell(d|z|)^\mu\le C V_{|z|}\), also when \(d|z|\) is small. At real arguments the new term in \(g_t\) is nonpositive, so the bounds \(|g_t|\ge c' V_{|z|}\) and \(c g_t+d g_s\le-c' V_{|z|}\) from §4 persist. By shrinking the sector, the complex values therefore satisfy
\[
       |g_t^2+g_s^2|\ge c' V_{|z|}^2,\qquad
             \Re\{z(c g_t+d g_s)\}\le-c' P_{|z|}.
\]
These estimates initially hold on a slightly wider sector and with \(|z|\ge T/3\), allowing relative Cauchy disks in the stated sector.

Use (Y9) and the same exponential differentiation as in §4. Then
\[
          \left|\frac{\mathcal B G_{T,1}}{G_{T,1}}(cz,dz)\right|
                                   \asymp |z|^5 V_{|z|}^6 ,
\]
and the logarithmic derivative of this quotient, multiplied by \(z\), is \(O(1)\) by the wider-sector bounds and Cauchy on relative disks. In the product rule for \(\mathcal B(G_{T,1}p(t/c))\), each derivative falling on \(p\) costs a factor \(1/c\) and removes a first-derivative weight of size \(V_{|z|}\) in the above upper estimate. This gives the first line of (Y16), since \(c\) stays away from zero. Also
\(\Re(z F'_{T,1}(z)/F_{T,1}(z))\le -c'P_{|z|}\) for large \(T\). Integrating in the positive radial multiplier from \(1\) to \(w\), using \(P_{u|z|}/u\ge c P_T\) for \(u\ge1\) by eventual monotonicity of \(V_r\), gives the second line. The third follows from \(|g(cz,dz)|\le C P_T\) on the disk by (Y5), the explicit \(h\) and \(K\le P_T\). The expressions for \(F_{T,p}\) used in this argument are the analytic continuations of the center trace (Y9).

## 7. Newton estimates for the differential and integral terms

The following two elementary bounds keep the constants independent of \(K\) and the minimum node spacing.

* If \(b_0\) is analytic on a neighborhood of \(|z-T|\le2H\), then for arbitrary node data \(f\),
\[
        \|\mathbf d(b_0 f)\|_1
            \le C\sup_{|z-T|\le2H}|b_0(z)|\,\|\mathbf d f\|_1.     \tag{Y17}
\]
Indeed interpolate \(f\) in the Newton basis. Multiplying a basis term \(N_k\) by \(b_0\) gives zero divided differences of orders below \(k\). At order \(j\ge k\) the normalized coefficient is \(H^{j-k}b_0[z_k,\ldots,z_j]\), by factoring out the preceding nodes. Cauchy's integral formula for the latter difference follows by summing the residues of \(b_0(z)/\prod_{i=k}^j(z-z_i)\) around the disk. It gives the bound \(2(2-D_0/H)^{-j+k-1}\sup|b_0|\), summable in \(j\ge k\). This proves (Y17).
* For real \(w\ge1\) and \(0\le r\le6\), the following estimate uses the derivative of \(p\) evaluated at \(wz\):
\[
      \|\mathbf d[p^{(r)}(w\,\cdot\,)]\|_1
         \le C_r (K/H)^r \exp[C_\delta K(w-1)]\,\|p\|_{\rm N}.
                                                                    \tag{Y18}
\]
For the proof start with one basis product \(N_j\). Differentiation \(r\) times amounts to removing \(r\) factors before evaluating the rest at \(wz\). Its total combinatorial prefactor is at most \(r!\binom jr H^{-r}\le(K/H)^r\), with the expression zero if \(r>j\). We must bound the coefficient norm of any remaining product. Process its original factors in increasing index order using
\[
          \frac{wz-z_i}{H}\,N_k(z)
                         = wN_{k+1}(z)+\frac{w z_k-z_i}{H}N_k(z).
\]
Consider terms taking the second option exactly \(l\) times. Just before the factor with original index \(i\), the current basis index \(k\) satisfies \(0\le i-k\le r+l\). Hence
\[
    |w z_k-z_i|
       \le (w-1)(T+D_0)+z_i-z_{\max(0,i-r-l)} .
\]
Because the nodes are ordered, the sum over all \(i<j\) of the last difference is at most \((r+l)D_0\): each successive gap occurs no more than \(r+l\) times. The first-option factors contribute at most \(w^K\). Summing products over the possible \(l\) second options is bounded by the \(l\)-th power of the sum of their individual bounds divided by \(l!\). Thus, including possible paths to the same final coefficient by the triangle inequality, the full norm is at most
\[
       w^K \sum_{l\ge0}
        \frac{[K(w-1)(T+D_0)+(r+l)D_0]^l}{H^l l!}.
\]
The \(l=0\) term in the sum is one. Use \((A+B)^l\le2^l(A^l+B^l)\) and \((r+l)^l/l!\le e^{r+l}\) for \(l\ge1\). The first series is bounded by \(\exp[2K(w-1)(T+D_0)/H]\) and the second is bounded uniformly since \(2eD_0/H<1\). Finally \(w^K\le e^{K(w-1)}\). This proves (Y18) on each basis term and hence for any \(p\) by the triangle inequality. In particular no factor \(\exp(C K D_0/H)\) is paid at \(w=1\).

Normalize the exact reading by
\[
         (\mathcal A p)(z)=\frac{q_{T,p}(z)}{z^3 F_{T,1}(z)}
\]
on the nodes. By (Y16), (Y17) and (Y18) at \(w=1\), the difference of its direct part from the identity has coefficient norm bounded by
\[
                     C\sum_{r=1}^6 (K/(H V_T))^r\,\|p\|_{\rm N}.
\]
To treat the integral, use (Y10) with \(w=1/v\). Its integrand after normalization has the form
\[
      K_z(w)\frac{F_{T,1}(wz)}{F_{T,1}(z)}
                  \sum_{r=0}^6 b_r(wz)p^{(r)}(wz),\quad b_0=1 .
\]
On the disk in (Y16), \(|K_z(w)|\le C |k_*|^2 T^{-2} w^{-1/2}\) by absolute summation. All the factors before each polynomial are holomorphic there. Apply (Y17) to them and (Y18) to each polynomial. Since \(K\le\epsilon_1 P_T,\ H=\delta T\), the integral in normalized Newton norm is at most
\[
  C|k_*|^2 T^{-2}
      \sum_{r=0}^6 (K/(H V_T))^r\|p\|_{\rm N}
      \int_1^\infty w^{-1/2} e^{-(c_{10}P_T-C_\delta K)(w-1)} dw
                \le C' |k_*|^2 T^{-2}P_T^{-1}\|p\|_{\rm N} .
\]
Choose \(\epsilon_1>0\) small enough first, so that \(C_\delta K\le c_{10}P_T/2\) and the direct error is at most \(1/4\) in operator norm. Then choose \(T\) large enough uniformly for \(|k_*|\le K_*\). With the vector of Newton coefficients denoted by \(\mathbf p\), this gives
\[
             \|\mathbf d(\mathcal A p)-\mathbf p\|_1
                                     \le\tfrac12\|\mathbf p\|_1 . \tag{Y19}
\]
This is an actual finite matrix inverse bound, with the full Volterra correction. The constant \(1/2\) can be replaced by \(1/3\) by reducing and enlarging the same parameters, leaving room for the corrections in §9. All coefficients of the matrix on real nodes are real.

## 8. Costs in the original data

For prescribed raw data \(y(z_j)\), the inverse of (Y19), (Y17) and the reciprocal estimate in (Y16) give
\[
      \|p\|_{\rm N}\le e^{C P_T}\|\mathbf d y\|_1 .                \tag{Y20}
\]
All estimates of the resulting harmonic function and its derivatives stated after (Y15) therefore have the same exponential order, since \(K\le\epsilon_1P_T\). For any fixed \(K\), divided differences of orders through \(K-1\) bounded in the ordinary scale cost at most a factor \(K(1+H)^{K-1}\) before (Y20), which is absorbable. This bound is independent of near-coincidences of the nodes. The confluent interpretation for a fixed collection of derivatives follows by continuous extension of the divided differences, since the basis, integral and matrix entries extend continuously, with the same inverse bound, when some consecutive real nodes coalesce.

For growing \(K\) assume the pair and spacing hypotheses after (Y14). The worst cost of passing from **values** to normalized divided differences is
\[
                   \|\mathbf d y\|_1\le
                            \exp(C_* K+C_*\log T)\,\|y\|_\infty . \tag{Y21}
\]
Indeed in any first \(l+1\) nodes, for a given member the \(l\) distances to its peers in increasing order have the lower bounds \(c'_* T^{-2}\) for the first, and \(c'_* (r-1)T/K\) for the \(r\)-th, \(2\le r\le l\). At most one peer is from the same pair. At pair-index distance \(p\ge1\) there are at most four members and the separation is at least \(p c_* T/K\), proving these estimates after reducing the constant. Hence for \(l\ge1\)
\[
 \begin{split}
    |H^l y[z_0,\ldots,z_l]|
      &\le (l+1)\|y\|_\infty
               \frac{H^l}{c'_* T^{-2}(c'_* T/K)^{l-1}(l-1)!}\\
      &\le C(l+1)T^3\frac{(C_* K)^{l-1}}{(l-1)!}\|y\|_\infty .
 \end{split}
\]
This follows by the leading-coefficient formula in the Lagrange interpolant. Summation, including the zeroth order, proves (Y21). In particular the intrapair gap is paid only once in each denominator, rather than a product over all pairs. If data are values and first differences divided by the intrapair gap, with gaps at most one, they give ordinary values bounded by twice the data bound. Equations (Y20)–(Y21) then apply as well.

## 9. Retaining all previously selected blocks

Here is a precise finite-step induction. It uses the full exact response map \(W\mapsto q\) given by (Y10) applied to \(F=\partial_xDW\). All statements allow any old and new directions in the stated real range. Assume previously selected finitely many rows are values or finite divided differences at fixed positive radii, or fixed derivatives there. Suppose they have a right inverse with columns \(U_1,\ldots,U_M\): their old data are exactly the coordinate vectors. Assume each column is a finite linear combination of the earlier generators (Y15), with exponents \(\mu_h<\mu\) strictly smaller than the new one. One can also use any fixed earlier generators satisfying the same two properties used below, namely the stated decay with holomorphic sector bounds for the new center response, and an exact old right inverse. If \(k_*\) varies in a bounded set we require the old right inverse coefficients to be uniformly bounded there. With the inductive construction started from the empty list this follows for each fixed previous list from the proved inverse bounds.

First, every earlier column has new-direction exact readings \(q_{U_l}(z)\) satisfying
\[
         |q_{U_l}(z)|\le C_{\rm old}
                         e^{-c_{\rm old}\Psi_{\mu_{\rm old}}(|z|)}
          \quad\text{in a fixed sector about the positive ray,
                   for large } |z|,\qquad
                 \mu_{\rm old}=\max_h\mu_h<\mu.                  \tag{Y22}
\]
For this estimate the old center parameter in the envelope remains fixed, while the new direction is variable. Indeed putting \(t=c z,\ s=d z\) in (Y9), the factor \(\exp(-A_h h_h(t))\) with \(h_h\) from (Y1) for the old exponent supplies \(\exp(-c\Psi_{\mu_h}(|z|))\) on a sufficiently small complex sector. The factor \(f_h(dz)\) is bounded there by (Y4) and the complex log estimate (Y5), uniformly including \(d=0\). Polynomial factors have fixed degree and the rational envelope has no poles in that sector. The same bounds with smaller constants on the exponent hold for the fixed derivatives by Cauchy on a narrower sector. Along \(wz,\ w\ge1\) the estimates integrate against the kernel using \(\Psi_{\mu_h}(w|z|)\ge w\Psi_{\mu_h}(|z|)\) at sufficiently large \(|z|\). This proves (Y22). The disk width \(\delta\) can be fixed to fit the earlier sectors as well, or chosen smaller before the new step.

Second, the old observation vector \(b_{\rm old}(p)\) of a new column \(W_{T,p}\) satisfies
\[
                  |b_{\rm old}(p)|_1
                          \le C_{\rm old} e^{C K}\|p\|_{\rm N}.
                                                                    \tag{Y23}
\]
In fact each old radius is fixed positive and (Y3) with its extension after (Y15) bounds the direct term and every fixed derivative. The corrected terms are integrals of the same derivatives on the outward real ray, with fixed polynomial factors in \(w\), times the kernel at the old radius and its fixed derivatives. The decay in (Y3) gives integrability; constants may depend on the earlier finite system. Use the real divided-difference bound by the corresponding supremum of derivatives for old divided differences. The same reasoning handles the original generators (Y1)–(Y2).

Subtract the old responses:
\[
                      \widehat W_{T,p}
                     =W_{T,p}-\sum_{l=1}^M b_{{\rm old},l}(p)U_l .
\]
This test annihilates all old rows exactly. Its effect on the normalized new matrix (Y19) has error at most
\[
        C_{\rm old}
          \exp\!\big(C K+C P_T
                             -c'_{\rm old}\Psi_{\mu_{\rm old}}(T)\big)
                                                        \|p\|_{\rm N}
                                                                    \tag{Y24}
\]
by (Y16), (Y17), (Y22), (Y23), using (Y17) with the constant polynomial for each old analytic response divided by the new normalization. This tends to zero because
\(\Psi_{\mu_{\rm old}}(T)/P_T=\ell(T)^{\mu-\mu_{\rm old}}\to\infty\).
For sufficiently large \(T\) the right side of (Y19) for the corrected columns can be taken to be at most \(2\|\mathbf p\|_1/3\). Thus (Y20)–(Y21) persist. The prior columns also obey (Y3) for the new exponent after increasing constants, so the cost of the corrected harmonic functions is bounded by \(C_{\alpha,{\rm old}}\exp(C P_T)\) times the prescribed data size for every fixed derivative, with analogous interior bounds. This includes the full cost of retaining old zero rows.

For **arbitrary** old data, first lift them by the prior right inverse, subtract their new readings from the target values, then solve by \(\widehat W_{T,p}\). The old-to-new matrix is bounded by (Y22) and, in Newton coordinates, by (Y17). The resulting full right inverse is therefore bounded by \(C_{\rm old}\exp(C P_T)\) for value data with the spacing in §8 or normalized divided differences. The bound is a statement at each finite step. It does not say that the inverse norms remain uniformly bounded over an infinite list.

## 10. Paired data without any loss as a pair coalesces

There is a stronger bound for values plus intrapair divided differences. Let consecutive pairs be separated by at least \(c_*T/K\), with both radii in the indicated block. Impose no lower bound on the positive gaps within pairs. Suppose for each pair \(x<y\) that
\[
               |b(x)|+\left|\frac{b(y)-b(x)}{y-x}\right|\le1 .
\]
Then
\[
                       \|\mathbf d b\|_1\le (1+T)e^{C_* K}.       \tag{Y25}
\]
To see this, in an initial string \(z_0,\ldots,z_l\), group each complete pair when computing the leading coefficient of its Lagrange interpolant. Write \(Q_*(z)=\prod_{z_j\ne x,y,\ j\le l}(z-z_j)\). The sum of the two terms is
\[
         \frac{b(y)-b(x)}{(y-x)Q_*(y)}
                 + b(x)\frac{1/Q_*(y)-1/Q_*(x)}{y-x}.
\]
For every \(v\in[x,y]\) the \(l-1\) distances to other nodes in increasing order are at least \(c'_* jT/K,\ 1\le j\le l-1\), by pair separation. Thus
\[
         \sup_{[x,y]} |1/Q_*|
               \le \frac{(C_* K/T)^{l-1}}{(l-1)!},\qquad
         \sup_{[x,y]} |(1/Q_*)'|
               \le (C_*K/T)\log(e+K)
                                \frac{(C_*K/T)^{l-1}}{(l-1)!}.
\]
Use the real mean-value theorem. A final unpaired first node of a pair costs at most \((C_*K/T)^l/l!\) by the same count. Multiply by \(H^l\), sum over all pairs and \(l\), and use the exponential series to obtain (Y25). This also covers the derivative limit as any intrapair gaps tend to zero. When using the actual values instead, the reciprocal minimum intrapair gap occurs at most as an overall factor in this estimate.

## 11. Choosing genuine pairs in a prescribed direction

For a fixed physical scale \(r>0\), offset \(D_{\rm off}\) and prescribed direction \(m\) use precisely
\[
       \rho_j^v=r(D_{\rm off}+(2j+v)^{1/3}),
       \quad v=0,1,\qquad j=2^m(2l-1),\quad l\ge1 .
\]
At large \(T\) choose an even \(K\) comparable to \(\epsilon_1 P_T\) in (Y14). In the middle half of the interval \([T,T+\delta_1 T]\) take \(K/2\) equally spaced targets with spacing comparable to \(\delta_1 T/K\). Round the ideal index \(\tfrac12(\rho/r-D_{\rm off})^3\) for each target to the nearest member of the indicated progression. For each fixed \(m,r,D_{\rm off}\) the displacement in radius is \(O(2^m r^3/T^2)\) by differentiation. The intrapair spacing is comparable to \(r^3/T^2\). These quantities are smaller than a fixed small fraction of the intended spacing for all sufficiently large \(T\), since \(K=O(T^2)\). Therefore distinct pairs are selected, stay inside the block and obey the required interpair separation, with inverse bounds (Y20)–(Y21) for fixed \(r\) or (Y25) for the value/divided-difference convention. When \(m\) varies between steps, one enlarges \(T\) to meet the indicated rounding condition. The same \(r,D_{\rm off}\) remain in use throughout.

For example fix \(\epsilon>0\), and choose strictly increasing exponents \(\mu_i\) in a compact subinterval of \((0,\epsilon)\). Use the above procedure in a sequence of prescribed directions, retaining all earlier rows at each finite step by §9. The sums over one new block of
\[
                         \frac{(\log\rho_j^0)^\epsilon}
                                      {(\rho_j^0)^2}
\]
are bounded below by a positive step-dependent constant times \((\log T)^{\epsilon-\mu_i}\). One can therefore arrange a lower bound of one for each new block, even after imposing any fixed finite lower bound on its starting radius from the earlier steps. The sum diverges in every direction visited infinitely often. This example concerns the availability and cost of the harmonic dual columns. No implication of a physical column match is asserted.
