# HM95. Nonzero threshold coupling at the mouth of a circular Dirichlet duct

Author calculation with an integer interval certificate. It concerns only the radial junction of a half-space and an infinite circular duct. No finite cap, real pole, or pure plane incidence follows here.

## 1. Result and interface

Let $D$ be the open unit disk in $\mathbb R^2$. The fluid consists of $x<0$ and the attached duct $x>0,\ u\in D$ with the open interface included. Impose zero Dirichlet data on the walls. Work in the rotation-invariant sector in $u$. Write $r_n=j_{0,n}$ and use the real signed orthonormal basis
$$
 \phi_n(u)=\frac{J_0(r_n |u|)}{\sqrt\pi J_1(r_n)},\qquad
 k=r_2,\quad \mu=\sqrt{k^2-r_1^2},\quad
 \beta_n=\sqrt{r_n^2-k^2}\quad(n\ge3).
$$
Indeed the radial Dirichlet eigenvalue equation gives these regular Bessel functions, and the radial sector of the Dirichlet Laplacian has a complete orthogonal eigenbasis by compactness of its resolvent. Subtracting the two radial equations and integrating gives
$$
 \int_0^1 t J_0(r_n t)J_0(\rho t)\,dt
 =\frac{r_n J_1(r_n)J_0(\rho)}{r_n^2-\rho^2}.
$$
Taking the removable limit at $r_n$ gives $J_1(r_n)^2/2$.

For $s\ge0$ use the outgoing branch $m(s)=\sqrt{s-k^2-i0}$, equal to $-i\sqrt{k^2-s}$ below $k^2$. Let $E$ denote zero extension. Put $M=E^*m(-\Delta_{\mathbb R^2})E$ and let $B$ act on the disk basis by $-i\mu,0,\beta_3,\beta_4,\ldots$. Then
$$
 \boxed{\left|\langle\phi_2,(M+B)^{-1}\phi_1\rangle\right|>0.0018.}
 \tag{HM95.1}
$$
The scalar product is conjugate linear in the first slot. This is a bound for the full radial operator.

For the physical junction take an incident $\phi_1 e^{-i\mu x}$ in the duct, outgoing radiation into the half-space and the open duct channel, no linear function of $x$ in channel two, and decay in all higher channels. Write the trace as $f=\sum f_n\phi_n$. The field in the duct is
$$
 e^{-i\mu x}\phi_1+(f_1-1)e^{i\mu x}\phi_1
      +f_2\phi_2+\sum_{n\ge3} f_n e^{-\beta_n x}\phi_n .
$$
Its $x$ derivative at zero is $-Bf-2i\mu\phi_1$. In the negative half-space the tangential Fourier transform is $e^{x m(|\xi|^2)}\widehat{Ef}(\xi)$, and the $x$ derivative restricted to the disk is $Mf$. This outgoing prescription also follows by taking twice the $x$ derivative of the outgoing single layer of density $Ef$. For $x<0$ the transformed convolution kernel before differentiation is the multiplier $e^{x m}/(2m)$, by the one-dimensional normal equation, or first with absorption and then its limit. The compactly supported density ensures radiation. The half-space prescription is unique by odd reflection of a solution with zero boundary data and outgoing uniqueness. Thus
$$
 (M+B) f=-2i\mu\phi_1,\qquad |f_2|>0.0176,
 \tag{HM95.2}
$$
where $4.9<\mu<5$ is certified below. Signs of individual eigenfunctions may be changed without affecting the two modulus bounds.

## 2. Trace form and the entire evanescent part

Take $V$ with norm squared $\sum_n r_n |f_n|^2$. Use the unitary plane transform $\widehat g(\xi)=(2\pi)^{-1}\int e^{-i\xi\cdot u}g(u)\,du$. Then
$$
 \int_{\mathbb R^2} |\xi|\,|\widehat{Ef}(\xi)|^2\,d\xi
 \le \sum_n r_n |f_n|^2.
$$
Indeed extend a finite sum by $e^{-r_n x}$ on $x>0$ for each mode, then by zero across the lateral wall. Its Dirichlet integral is the right side. At each $\xi$ the one-dimensional energy bounds $|\xi|$ times the squared boundary value by completing the square. Pass by density. Since $|m(|\xi|^2)|\le k+|\xi|$, this proves boundedness $M,B:V\to V^*$ and justifies the half-space trace. The Fourier formula gives finite energy on bounded slabs in that half-space by integrating the decaying high frequencies in $x$ and bounding the remaining frequencies on finite intervals. In the duct the decaying modes have finite energy near the interface precisely when $\sum_{n\ge3}r_n |f_n|^2<\infty$, since $\beta_n/r_n$ is bounded above and below there. Thus the two extensions have the required local energy and give a weak solution by equality of traces and matching normal derivatives at the mouth. Conversely, radial tests compactly supported on the disk suffice for the derivative equation since they are dense in $V$ by approximating finite eigenfunction sums in $H^1_0(D)$ and averaging in angle.

Let $P$ project onto the first two modes, $Q_h=I-P$, and $C=Q_h(M+B)Q_h$ on $Q_h V$. This space has equivalent norm $\|v\|_\beta^2=\sum_{n\ge3}\beta_n|v_n|^2$. Since $\Re m\ge0$, the real part of the form of $C$ is at least $\|v\|_\beta^2$. Hence $C$ is invertible by the coercive form theorem and
$$
 \|C^{-1}g\|_\beta\le\|g\|_{\beta^{-1}},
 \qquad \|g\|_{\beta^{-1}}^2=\sum_{n\ge3}|g_n|^2/\beta_n.
$$
The kernel of the full operator is trivial, since
$$
 \Im\langle f,(M+B)f\rangle
 =-\mu |f_1|^2-\int_{|\xi|< k}\sqrt{k^2-|\xi|^2}\,
                       |\widehat{Ef}(\xi)|^2\,d\xi .
$$
Vanishing forces the Fourier transform of a compactly supported function to vanish on an open disk, hence everywhere by analyticity. Elimination of $C$ now gives an injective two-dimensional Schur complement $S_d$, proving bijectivity of the full operator.

Write $M_{ij}=\langle\phi_i,M\phi_j\rangle$. The real radial basis has real radial Fourier transforms, so $M_{ij}=M_{ji}$ with no complex conjugation. Define
$$
 R_i=\sum_{n\ge3}\frac{|M_{ni}|^2}{\beta_n},\qquad i=1,2.
$$
For $i,j\le2$ the entries after elimination satisfy
$$
 (S_d)_{ij}=B_{ij}+M_{ij}-D_{ij},
 \qquad
 D_{ij}=\sum_{n\ge3} M_{in}(C^{-1}Q_h M\phi_j)_n,\qquad
 |D_{ij}|\le\sqrt{R_i R_j}.
 \tag{HM95.3}
$$
This Cauchy inequality needs no self-adjointness of $C$.

## 3. An upper bound for the weighted leakage

Put $s=|\xi|^2$ and $F_j(s)=r_j J_0(\sqrt s)/(r_j^2-s)$, taking removable limits. The radial integral in §1 gives $\widehat{E\phi_j}=\pi^{-1/2} F_j(s)$ and $2\pi |\xi|\,d|\xi|=\pi\,ds$. Hence
$$
 M_{ij}=\int_0^\infty m(s)F_i(s)F_j(s)\,ds.
$$
Use the full-plane column norm before restricting to the disk. Plancherel, $\|E\phi_i\|_2=1$ and $\|\nabla E\phi_i\|_2^2=r_i^2$ give
$$
 T_i=\int_0^\infty |s-k^2|F_i(s)^2\,ds
 =r_i^2-k^2+2\int_0^{k^2}(k^2-s)F_i(s)^2\,ds.
$$
In particular $\sum_{n\ge1}|M_{ni}|^2\le T_i$ by restriction and Bessel's inequality. For $b_3=6.6,b_4=10.4,b_5=13.8,b_6=17.2$ the certificate checks $\beta_n>b_n$ for $3\le n\le6$. Monotonicity then gives
$$
 R_i\le U_i=\sum_{n=3}^5\frac{|M_{ni}|^2}{b_n}
      +\frac{T_i-\sum_{n=1}^5|M_{ni}|^2}{b_6}.
 \tag{HM95.4}
$$
All modes from six onwards, including their interactions in $C$, are covered by (HM95.3)–(HM95.4).

The following are outward bounds from the integer certificate in §4.

| Quantity | Certified interval |
|---|---|
| $T_1$ | $[25.674453,25.674454]$ |
| $T_2$ | $[12.900472,12.900473]$ |
| $\Re M_{21}$ | $[0.216986,0.230262]$ |
| $\lvert M_{21}\rvert^2$ | $[0.053182,0.059120]$ |
| $\lvert M_{11}\rvert^2$ | $[24.741123,24.741708]$ |
| $\lvert M_{22}\rvert^2$ | $[4.959631,5.039614]$ |
| $U_1$ | $[0.056657,0.058104]$ |
| $U_2$ | $[0.507412,0.533383]$ |
| $U_1 U_2$ | $[0.028748,0.030992]$ |

The last three intervals enclose upper-bound expressions. Their left endpoints need not bound the actual leakage from below.

In particular $|M_{21}|>0.230$ and $|D_{21}|<\sqrt{0.031}<0.177$, so $|(S_d)_{21}|>0.053$ and even $\Re((S_d)_{21})>0.039$. Both off-diagonal entries have modulus $<0.25+0.177<0.43$. Also
$$
 |(S_d)_{11}|<5+5+0.059<10.1,\qquad
 |(S_d)_{22}|<2.25+0.534<2.8 .
$$
It follows that $|\det S_d|<10.1\cdot2.8+0.43^2<29$. The inverse entry in (HM95.1) equals $-(S_d)_{21}/\det S_d$, of modulus $>0.053/29>0.0018$.

## 4. Reproducible integer certificate

Run [mirror_hm95.py](../checks/hm-mirror/mirror_hm95.py) with standard Python 3 and assertions enabled. It imports no modules. For example, in this directory run `python -I -S mirror_hm95.py`. A recorded run is in [mirror-hm95.log](../checks/hm-mirror/mirror-hm95.log). The input integers for root locations are only proposals, checked by the script.

### Polynomial enclosure and roots

Take $S=2048,\ N=160,\ x=s/S$ and
$$
 J_0(\sqrt{s})=\sum_{d=0}^\infty c_d x^d,\quad
 c_0=1,\qquad c_{d+1}=-512 c_d/(d+1)^2.
$$
The script checks $\sum_{d=1}^N d|c_d|<10^{24}$ and $2(N+1)|c_{N+1}|<10^{-130}$. The ratio for $d|c_d|$ is $512/[d(d+1)]$, less than $1/2$ for $d\ge N$. Thus on $0\le x\le1$ both the omitted series and its first divided differences are bounded by $10^{-130}$.

At each proposed pair of endpoints $f/10^{90},(f+1)/10^{90}$, the code evaluates the polynomial at the squared endpoint divided by $S$ and adds the symmetric truncation interval. It verifies opposite signs and the ordering of the six intervals. To verify indexing, $J_0$ is positive through $2$ by its alternating series starting with $1-r^2/4$ and a strictly positive remaining tail there for $r>0$. For $r\ge2$ write $w(r)=\sqrt r J_0(r)$. Then
$$
 w''+\big(1+1/(4r^2)\big)w=0.
$$
Two zeros on this ray are separated by at least $\pi/\sqrt{17/16}>3$, by integrating the equation between them and using the Dirichlet interval inequality. The first upper endpoint is less than $2+3$ and each next upper endpoint is less than the preceding lower one plus $6$. Thus no zero is skipped and each enclosure contains just one. The resulting intervals also certify all bounds on $\mu$ and $\beta_n$ used above.

### Removable poles and finite integrals

For $z_j=r_j^2/S$, the analytic quotient has polynomial approximation
$$
 p_j(x)=-\frac{r_j}{S}\sum_{d=1}^N c_d
                    \sum_{\ell=0}^{d-1} x^\ell z_j^{d-1-\ell}.
$$
Indeed subtract the exact zero at $z_j$ before dividing. Since $r_j/S<1$, one has $|F_j(Sx)-p_j(x)|<10^{-130}$ and $|p_j(x)|<10^{24}$ throughout $[0,1]$. In particular no separation of quadrature nodes from a Bessel zero is needed. The script's function `column` obtains the coefficients by descending Horner recursion.

For $L=40$ we have $k^2+L^2<S$. The substitutions $s=k^2(1-u)$ on the propagating band and $s=k^2+L^2u$ on the finite evanescent band both use $0\le u\le1$. Let $p^-_{ij}(u)$ and $p^+_{ij}(u)$ be the resulting products $p_i(s/S)p_j(s/S)$. For any polynomial $p=\sum_d p_d u^d$ set
$$
 I_{1/2}(p)=\sum_d\frac{2p_d}{2d+3},\qquad
 I_1(p)=\sum_d\frac{p_d}{d+2}.
$$
They integrate the polynomial against $u^{1/2}$ and $u$ respectively. The three quantities
$$
 \begin{split}
 -\Im M_{ij},\qquad
 &\int_{k^2}^{k^2+L^2}\sqrt{s-k^2}\,F_i F_j\,ds,\qquad
 \int_0^{k^2}(k^2-s)F_i^2\,ds
 \end{split}
$$
are enclosed respectively by $k^3 I_{1/2}(p^-_{ij})$, $L^3 I_{1/2}(p^+_{ij})$, and $k^4 I_1(p^-_{ii})$, each enlarged symmetrically by $10^{-95}$. Indeed the product error is $<3\cdot10^{-106}$ and all scale factors are $\le64000$.

### Remaining real integral

For $r\ge1$ the energy $w'(r)^2+(1+1/(4r^2))w(r)^2$ has derivative $-w(r)^2/(2r^3)$. At $1$ it is less than one by $0.75<J_0(1)<0.77$ and $0.43<J_1(1)<0.45$ from the alternating series and $w'(1)=J_0(1)/2-J_1(1)$. Consequently $J_0(\sqrt s)^2\le s^{-1/2}$ for $s\ge1$. With $T=k^2+L^2>1600$, $i,j\le5$ and $r_i,r_j<15$, the omitted real integral satisfies
$$
 0\le\int_T^\infty \sqrt{s-k^2}F_i(s)F_j(s)\,ds
 \le \frac{r_i r_j}{1600(1-225/1600)^2}
 <\frac{r_i r_j}{1000}.
$$
Here both denominators of the signed transforms are negative. The upper bound follows by integrating $s^{-2}$ with the indicated uniform denominator correction.

All interval endpoints are integers divided by $10^{150}$. Products use the minimum and maximum of all four endpoint products with floor and ceiling after rescaling. Division is only by positive integers, with the same outward rounding. Squaring also includes zero if the interval crosses it. Coefficients are shifted and multiplied with these operations. The log rounds displayed intervals further outwards to multiples of $10^{-6}$. No floating-point evaluation enters the certificate.
