# HM95. A nonzero cutoff coupling for the unit disk, by real inequalities

This is a native author proof for the cylindrical mouth in HM. It concerns the full outgoing operator, including **all** evanescent modes. It uses elementary Bessel estimates and four finite rational polynomial integrals. The companion file hm95_rationals.py only checks those finite rational inequalities. No sampled integral, limiting absorption approximation, or numerically truncated matrix is used.

## 1. Claim and spaces

Let $D$ be the open unit disk. Write $\alpha_j=j_{0j}$ for the successive positive zeros of $J_0$, and put
$$
          a=\alpha_1,\qquad k=\alpha_2,\qquad
 \phi_j(r)=\frac{J_0(\alpha_j r)}{\sqrt\pi J_1(\alpha_j)}
            \quad (0\le r<1).
$$
The signed choice of normalization fixes the sign in the estimates. Changing the sign of any of the real normalized eigenfunctions does not affect nonvanishing. Let $M$ be extension by zero to the whole plane, application of $\sqrt{-\Delta-k^2-i0}$ and restriction to $D$. Let $B=\sqrt{-\Delta_D-k^2-i0}$ with the Dirichlet Laplacian on $D$. Thus the root is positive on positive arguments and negative imaginary on negative arguments. Set $S=M+B$.

**Theorem.** At this exact cutoff,
$$
                    (\phi_2,S^{-1}\phi_1)_{L^2(D)}\ne0 .          \tag{95.1}
$$
More precisely the effective two-mode Schur matrix after elimination of the entire radial tail has off-diagonal entry with real part strictly larger than $0.015$ in the indicated normalization.

Here the form domain has norm squared $\sum_n \sqrt{\lambda_n}|f_n|^2$ in any orthonormal Dirichlet basis of eigenvalues $\lambda_n$ on $D$. The full-plane multiplier $|\xi|$ compressed to zero-extended traces is bounded above by $\sqrt{-\Delta_D}$ as forms. Indeed take the decaying harmonic extension $\sum_n f_n e^{-t\sqrt{\lambda_n}}e_n$ in the half-cylinder, and extend it by zero laterally. Its Dirichlet integral is the displayed norm squared. The full half-space minimum is the form of $|\xi|$ by the Fourier transform. This proof extends by completion from finite sums.

Consequently $M$ and $B$ are bounded from the form space to its dual. The real part of $S$ is coercive there. The real part of $B$ controls the high Dirichlet tail, and $\Re M$ is strictly positive on every nonzero vector, since the Fourier transform of a compactly supported function cannot vanish for all $|\xi|>k$. If the unit-sphere infimum were zero, the tail would go to zero strongly and a nonzero finite-dimensional limit would contradict that strict positivity. This proves invertibility by the coercive form theorem, including exactly at a cutoff. The unique solution for $\phi_1$ is radial by rotation invariance. In the radial space the $\phi_j$ form the real orthonormal Dirichlet eigenbasis by separation in the disk. The proof uses the first *two radial* modes, without any assumption on the order or number of nonradial open channels.

## 2. Reduction by a real order bound

Write $M=R-i C$ in this real basis. Both $R,C$ are real symmetric positive semidefinite forms. Let $L=\{1,2\}$ and $H=\{3,4,\ldots\}$. Then $B_H$ is diagonal with entries
$$
                       \gamma_j=\sqrt{\alpha_j^2-k^2}.
$$
We will use the elementary estimates
$$
 2.4048255<a<2.4048257,\quad 5.5200780<k<5.5200782,\qquad
 \alpha_j>8.5+3(j-3),\quad \gamma_j>\tfrac34\alpha_j
                                           \quad(j\ge3).        \tag{95.2}
$$
They are verified in §5. By the harmonic extension comparison,
$$
      R_H\le \tfrac43 B_H,\qquad
      R_H\le \tfrac47 X\le\tfrac35 X,\qquad X=B_H+R_H .
$$
Eliminating $H$ gives the exact Schur matrix
$$
             S_{\rm eff}=S_{LL}-K,\qquad
             K=M_{LH}(X-i C_H)^{-1}M_{HL}.
$$
Both $S_{\rm eff}$ and $K$ are complex symmetric. We need the following two-sided order bounds on real quadratic forms:
$$
     -C_{LH}B_H^{-1}C_{HL}\ \le\ \Re K\ \le\ \tfrac35 R_{LL}.
                                                                    \tag{95.3}
$$
To see them give the high space the real Hilbert norm of $X$. For $u\in\mathbb R^2$ let $p,q$ be the real Riesz representatives of $R_{HL}u,C_{HL}u$ there. Write $D_1$ for the bounded self-adjoint representative of $C_H$. Using the bilinear extension of the real inner product,
$$
                   u^\top K u=(p-iq)^\top(I-iD_1)^{-1}(p-iq).
$$
Its real part is between $-\|q\|^2$ and $\|p\|^2$. This follows by the spectral theorem from the exact scalar identities
$$
 \Re\frac{(p-iq)^2}{1-i t}
        =p^2-\frac{(t p-q)^2}{1+t^2}
        =-q^2+\frac{(p+t q)^2}{1+t^2}.
$$
The first lower bound of (95.3) follows from $X\ge B_H$. For the upper bound, the Cauchy inequality for $R$ gives
$$
 |(R_{HL}u)(h)|^2\le (u^\top R_{LL}u)\,R_H[h,h]
                 \le \tfrac35 (u^\top R_{LL}u) X[h,h].
$$
This proves (95.3) on the full infinite-dimensional complement.

Apply the upper inequality to $(3,1)$ and the lower to $(3,-1)$, and subtract. Since $B_{12}=0$ we obtain
$$
 \begin{split}
        12\Re (S_{\rm eff})_{12}
             &\ge \tfrac35\,\mathcal R-\mathcal C,\\
        \mathcal R&=14R_{12}-9R_{11}-R_{22},\\
        \mathcal C&=\sum_{j\ge3}\frac{(3 C_{1j}-C_{2j})^2}{\gamma_j}.
 \end{split}                                                       \tag{95.4}
$$
The point of the two different real order bounds is that the propagating correction involves a **difference** with cancellation, and the evanescent integral for $\mathcal R$ has a favorable whole tail.

## 3. Real part above cutoff

With the unitary two-dimensional Fourier transform, at radial frequency $\rho$,
$$
           \widehat{\phi_j}(\rho)=
            \frac{\alpha_j J_0(\rho)}{\sqrt\pi(\alpha_j^2-\rho^2)} .
$$
Indeed the Bessel radial equation integrated against the order-$j$ mode gives this identity by the endpoint Wronskian. The apparent singularities are removable. Thus
$$
 R_{ij}-i C_{ij}
   =2\alpha_i\alpha_j\int_0^\infty
        \frac{\rho\sqrt{\rho^2-k^2-i0}\ J_0(\rho)^2}
                  {(\alpha_i^2-\rho^2)(\alpha_j^2-\rho^2)}\,d\rho.
                                                                    \tag{95.5}
$$
Put $A=a^2$, $K_0=k^2$, $b=K_0-A$ and $g(y)=J_0(\sqrt y)$ for $y\ge0$. In the real part take $t=\sqrt{\rho^2-K_0}$ and define
$$
                 z(t)=\frac{a}{k}\frac{t^2}{t^2+b}.
$$
Then
$$
        \mathcal R=2K_0\int_0^\infty
          \frac{g(K_0+t^2)^2}{t^2}\big(14z-9z^2-1\big)\,dt.     \tag{95.6}
$$
For $t\ge6$, $1/4<z<0.44$ by (95.2), so the integrand is nonnegative. For $0\le t\le6$ use $24<b<25$, $0.435<a/k<0.44$, so $z<0.264$ and $(a/k)(14-9z)>5$. The tangent inequality $1/x\ge2/40-x/40^2$ gives
$$
           14z-9z^2\ge 5\,\frac{t^2}{t^2+b}
                         \ge\frac{t^2(55-t^2)}{320}.
$$
Let
$$
  U=\int_0^6(55-t^2)g(K_0+t^2)^2\,dt,\qquad
  V=\int_0^6 g(K_0+t^2)^2\,\frac{dt}{t^2}.
$$
The finite polynomial bounds of §5 give $U>8.5$ and $V<0.019$. Consequently
$$
       \mathcal R\ge 2K_0(U/320-V)>
                     60(8.5/320-0.019)>0.45.                    \tag{95.7}
$$

## 4. Propagating part and the full mode sum

In $C_{ij}$ of (95.5) take $t=\sqrt{K_0-\rho^2}$ and $y=K_0-t^2$. Set
$$
        E(t)=(3a-k)t^2+k b>0,\qquad
        G(y)=\frac{g(y)-g(A)}{A-y}.
$$
Use the continuous secant at $y=A$. As $g(A)=0$, combination of the two rows gives exactly
$$
    \alpha_j (3C_{1j}-C_{2j})=
          2\int_0^k\frac{E(t)(A-y)G(y)^2}{1-y/\alpha_j^2}\,dt .
$$
For
$$
 I=2\int_0^k E(t)(A-y)G(y)^2\,dt,\qquad
 J=2\int_0^k E(t)(A-y)^2G(y)^2\,dt
$$
the same finite bounds give $2<I<3$ and $0<J<150$. Splitting the denominator at $y=A$ yields
$$
  \alpha_j (3 C_{1j}-C_{2j})
     =\frac{1}{1-A/\alpha_j^2}
          \left(I-2\int_0^k
           \frac{E(t)(A-y)^2G(y)^2}{\alpha_j^2-y}\,dt\right).
                                                                    \tag{95.8}
$$
The last subtracted quantity lies between zero and $J/(\alpha_j^2-K_0)<4$. The prefactor is less than $1.1$. Thus $|3 C_{1j}-C_{2j}|<4/\alpha_j$ for every $j\ge3$. By (95.2) and integral comparison of the decreasing series,
$$
 \mathcal C\le\frac{64}{3}\sum_{n=0}^\infty(8.5+3n)^{-3}
       \le\frac{64}{3}\left(\frac{1}{8.5^3}+\frac{1}{6(8.5)^2}\right)
       <0.09.                                                      \tag{95.9}
$$
Thus (95.4) gives $\Re(S_{\rm eff})_{12}>0.015$. The complex symmetric two-by-two matrix is invertible since $S$ and its high block are invertible. Its inverse $(2,1)$ entry is $-(S_{\rm eff})_{12}/\det S_{\rm eff}\ne0$, and this is exactly the tested entry of $S^{-1}$. This concludes (95.1) subject only to the elementary finite estimates below.

## 5. Four elementary integral bounds

All displayed terminating decimals in the proof can be read as rational numbers. Use
$$
 a_0=2.4048256,\qquad k_0=5.5200781,\qquad e=10^{-7},\qquad
 g_N(y)=\sum_{j=0}^{18}\frac{(-1)^j y^j}{4^j(j!)^2}.
$$
On $[0,68]$ the alternating tails after degree $18$ give
$$
      |g-g_N|<2\cdot10^{-11},\qquad
      |g'-g_N'|<5\cdot10^{-12},
$$
by the respective first omitted terms. In units of $10^{-9}$ the values of $g_N(r^2)$ at $r=a_0-e,a_0+e,k_0-e,k_0+e$ lie respectively in
$$
                   (29,30),\quad(-74,-73),\quad(-38,-37),\quad(30,31).
$$
The Bessel series is positive through $r=2$, by grouping the first pair and then successive pairs. For $r\ge2$, $u=\sqrt r J_0(r)$ solves $u''+(1+1/(4r^2))u=0$. Consecutive zeros are separated by at least $\pi/\sqrt{17/16}>3$ by the one-dimensional Dirichlet inequality. Thus the two bracketed zeros are the first two, and the rest satisfy the lower bound of (95.2). The bound on $\gamma_j$ follows from $k<5.521$ and $\alpha_j>8.5$.

Here is a short exact-sum verification of the integral inequalities, specifying the rational operations to make the margins reproducible. Put $A_0=a_0^2$, $K_1=k_0^2$, and define the polynomial secant
$$
   Q(c,z)=\sum_{j=1}^{18}\frac{(-1)^j}{4^j(j!)^2}
                  \sum_{l=0}^{j-1} z^l c^{j-1-l}.
$$
For a polynomial $P(z)=\sum p_l z^l$ write
$$
                     [P]_r=\sum_l\frac{p_l r^{2l+1}}{2l+1}.
$$
This equals the integral of $P(t^2)$ from zero to $r$. Use the following polynomials in $z$:
$$
 \begin{split}
 P&=Q(K_1,K_1+z)^2,\qquad D=A_0-K_1+K_1z,\\
 E_0&=(3a_0-k_0)K_1z+k_0(K_1-A_0),\\
 W&=2k_0 E_0 D\, Q(A_0,K_1-K_1 z)^2 .
 \end{split}
$$
Direct rational summation gives
$$
 \begin{array}{c|c}
     U_0=[z^2(55-z)P]_6 &(8.8,8.9)\\
     V_0=[zP]_6 &(0.0182,0.0184)\\
     I_0=[W]_1 &(2.45,2.47)\\
     J_0^{\rm sum}=[DW]_1 &(140,141)
 \end{array}                                                     \tag{95.10}
$$
These are small finite sums, also checked by the companion rational script using coefficient multiplication and the displayed bracket formula.

To bound the total errors, first note
$$
       |g'|\le1/4,\qquad |g''|\le1/32\qquad(y\ge0).
$$
Indeed use the integral average of $\cos(\sqrt y\sin\theta)$ on $0\le\theta\le\pi$, verified from the power series by the even sine moments. Its first derivative uses
$\operatorname{sinc}(x)=\int_0^1\cos(t x)\,dt$ and costs at most half the average of $\sin^2\theta$. Differentiating this last integral representation costs at most $(1/4)(1/3)$ times the average of $\sin^4\theta$, giving the stated second bound. Since
$|A-A_0|<5\cdot10^{-7}$ and $|K_0-K_1|<1.2\cdot10^{-6}$,
the exact secants on the line segments $[K_0,K_0+t^2]$ and between $A$ and $K_0(1-u^2)$ differ from their polynomial versions at the reference parameters by less than $4\cdot10^{-8}$. This follows by integrating the first derivative on the segment and using the second derivative bound for the perturbed arguments. Both versions have magnitude below $0.251$, so the differences of their squares cost less than $3\cdot10^{-8}$. Secant orientation is immaterial after squaring.

For $U,V$ use $g(K_0)=0$ before replacing the secant. The errors in (95.10) for these two integrals are bounded respectively by
$$
   3\cdot10^{-8}\cdot55\cdot6^5/5<0.003,\qquad
   3\cdot10^{-8}\cdot6^3/3<0.000003.
$$
For $I,J$ first put $t=k u$, $0\le u\le1$. The factors $2k,E(ku),A-y,G(y)^2$ and their reference versions are bounded in absolute value respectively by $12,200,25,0.064$. Their differences are bounded by $2\cdot10^{-7},4\cdot10^{-5},2\cdot10^{-6},3\cdot10^{-8}$, by substitution and the secant estimate. A telescoping product bound gives $|I-I_0|<0.01$, $|J-J_0^{\rm sum}|<0.2$, using the additional factor $A-y$ for $J$. These bounds prove all claims used in §§3–4, entirely at the exact Bessel cutoff.

## 6. Scope

For a mouth equation $S t=c\phi_1$ with $c\ne0$, the cutoff coefficient of $t$ is nonzero. If the incident trace is a multiple of $\phi_1$ alone, subtracting it to obtain the reflected trace leaves this coefficient unchanged. At cutoff this is a trace amplitude, not a positive outgoing flux in the cutoff mode. The estimate does not construct a finite top wall, move an oblique pole or prove the pure primitive condition (O4). Those are independent physical steps.
