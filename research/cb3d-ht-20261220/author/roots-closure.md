# One prescribed unit incident plane, common outgoing field and complete half-turn walls

## A full real pair, a second even chamber mode and the unpaid second quadrature

The three-dimensional CB question asks whether the complete complex far field of one fixed unit plane determines every legal smooth connected sound-soft material with connected entire boundary and connected own exterior, at each prescribed positive frequency. This author calculation concerns its half-turn counterexample test. **It does not give a counterexample.** The unfulfilled trace is bounded below on both complete walls. No verification was submitted.

Work at frequency one, with $p=e^{iz}$ and half-turn $T_0(x,y,z)=(-x,-y,z)$. The construction uses one common outgoing series in the complement of an arbitrarily small central ball. We do not assume that these data are the far field of either material.

## 1. What is attained together

Fix an arbitrary integer $N\ge6$ and a prescribed positive exponent $B$. For arbitrarily large $T$, the following choices can be made simultaneously.

* There are two legal real analytic star bodies $A\ne T_0 A=B_0$, with just one transverse intersection circle $x=0$, $|X|=R$, where $R/T\to1$. Both walls lie in $R-6<|X|<R+6$, meet orthogonally and are strictly star shaped with a **uniform** positive lower bound on $\widehat X\cdot\nu$. The connected chamber $Q=B_0\setminus\overline A$ lies in $x>0$ and has volume bounded below by $cT^2$. The common exterior is connected.
* A **single** $U=e^{iz}+v$, with $v$ genuinely outgoing in three dimensions, is even in $x$ and in $y$. Its FF4 amplitude $F$ is real analytic on the sphere and satisfies
\[
             \Im F(e_z)=\|F\|_{L^2(S^2)}^2/(16\pi^2),\qquad
             F(e_z)=2\pi i T^2+o(T^2).                         \tag{C1}
\]
There is no extra incident wave. The constructed $v$ has no source outside the common material.
* Put $H=\Re U$, $K=\Im U$. The exact real zero set of $H$ includes **both complete walls**. Each is an analytic signed radial branch through the fixed poles. There are other branches at this circle. The common leading order is six, not two. On the circle $K$ has the same jets as $H$ through the prescribed order $N$. The order of the first nonzero trace of $K$ on each wall can be chosen to be any multiple of four strictly greater than $N$. The real conormal of $H$ gives an exact chamber trace and the chamber mode has interior sign changes.
* In the actual $Q$, the eigenvalue $1$ of the Dirichlet Laplacian has real multiplicity at least two **already among functions even in $y$**. Thus the existence of a second mode is not obtained by counting a parity unavailable to $U$.
* Nevertheless, on each entire wall the remaining pressure-free Dirichlet requirement fails by
\[
             \|K\|_{L^2(\partial A)}\ge T^B,\qquad
             \|K\|_{L^2(\partial B_0)}\ge T^B.                 \tag{C2}
\]
Any physical replacement of the outgoing wave by that for a uniformly star-shaped hard wall in this fixed-width shell must change the FF4 norm by at least $c T^{2/3}(\log T)^{1/3}$ **on an explicit angular band alone**. More precisely this is a lower bound on the norm of the difference of the amplitudes. The total amplitude norm is of order $T$.

Thus the equal-pressure requirement has not been replaced by an optical or finite-jet test. The mechanism producing (C2) is an actual large radial response at a grazing spherical degree. The choice of $B$ changes a constant in the cut used below. The fields are not claimed to satisfy a uniform bound inferred from the incident data for a true Dirichlet scatterer.

## 2. A regular radial pair from an outgoing derivative polynomial

### 2.1. Fixing a high critical circle

In this section $m=6$. We first build an outgoing field $W_R$ with only finitely many angular degrees. It will be just one term of the construction. Let $r=|X|$, $G=e^{ir}/r$, $D=r^{-1}\partial_r$ and
\[
         b_j(r)=D^jG/G,\qquad b_0=1,\qquad
         b_{j+1}=r^{-1}b'_j+(i/r-1/r^2)b_j.
\]
These are polynomials in $1/r$, with first term $(i/r)^j$. Use
\[
       \left.\frac{\partial_x^{2j}G}{(2j-1)!!}\right|_{x=0}
                      =D^jG ,
\]
where $(-1)!!=1$, by expanding in the added squared distance $x^2$. For fixed $R$ form a linear combination of $(R/i)^j b_j(r)$, $0\le j\le m$, with polynomial coefficients here meaning scalar weights $d_{j,R}$ independent of $r$. As functions of $w=R/r$ these basis polynomials converge on compact sets with all derivatives to $w^j$ at rate $O(1/R)$. Choose the weights uniquely so their sum $b_R(w)$ has the same derivatives through $m$ at $w=1$ as $(w-1)^m$. This is invertible for large $R$ by polynomial interpolation at one point. The weights are bounded and tend to the coefficients of $(w-1)^m$. In particular
\[
     b_R(w)=(w-1)^m[1+O(1/R)]
\]
on fixed compact sets with a polynomial $O(1/R)$ factor. Define
\[
 W_R=(-1)^{m/2}e^{-iR}R^{m+1}
           \sum_{j=0}^m d_{j,R}(R/i)^j
                         \frac{\partial_x^{2j}G}{(2j-1)!!}.       \tag{C3}
\]
This is even in $x$ and axisymmetric about $x$. Its far field has degree at most $2m$ and size $O(R^{2m+1})$. We will multiply it by a small positive scalar.

Write $s=r-R$, $X_1=x$ and
\[
               W_R=e^{is} P_R(s,X_1).
\]
Repeated differentiation of $G$ shows that $P_R$ is a polynomial of degree at most $m$ in $X_1^2$. Its coefficients, as functions of $s$ on any fixed bounded complex neighborhood of $[-10,10]$, obey
\[
                  P_R(s,X_1)=P(s,X_1)
                             +O(R^{-1})(1+|X_1|^{2m}),           \tag{C4}
\]
with coefficientwise derivative estimates. The limit is specified by
\[
 \begin{split}
   e^{is}P(s,X_1)
      &=(-1)^{m/2} i^{-m}
           \left.\partial_\xi^m
             \left(e^{i\xi s}\cosh(X_1\sqrt{\xi^2-1})\right)
                                               \right|_{\xi=1},\\
   P(s,X_1)&=\left.
           f_{X_1}(\partial_w)\,w^m\right|_{w=is},\qquad
           f_{X_1}(z)=\cosh(X_1\sqrt{2z+z^2}) .
 \end{split}                                                      \tag{C5}
\]
There is no choice of a square-root branch in these entire series.

Here is a direct proof of (C4). On $X_1=0$ the value is $(-1)^{m/2}e^{is}R^{m+1}b_R(R/(R+s))/(R+s)$, tending to $(-1)^{m/2}e^{is}s^m$ with the stated rate. On functions of $(s,X_1)$ the Helmholtz operator is
\[
         \partial_s^2+\partial_{X_1}^2+1+
                 (2/r)\partial_s+(2 X_1/r)\partial_s\partial_{X_1}.
\]
The coefficient of $X_1^{2j+2}$ is therefore determined from that of $X_1^{2j}$ by applying
$-[\partial_s^2+1+(2+4j)r^{-1}\partial_s]/[(2j+2)(2j+1)]$.
This proves coefficientwise convergence by finite induction. The limit solves the two-dimensional Helmholtz equation even in $X_1$, with the indicated Cauchy data at $X_1=0$. Differentiating the displayed plane-separated family shows (C5) by the same coefficient recursion. In particular all terms of $W_R$ of total degree less than $m$ at the seam vanish exactly, and its degree-$m$ part is
\[
                       (-1)^{m/2}\Re(s+iX_1)^m                  \tag{C6}
\]
as a real polynomial. Indeed the normalization of the $s^m$ coefficient is exact and the top differential operator at the origin is the plane Laplacian. One also sees the vanishing of each lower order by the recursion.

### 2.2. Phase ordering at every nonzero latitude

For real $X_1\ne0$, every zero of the polynomial $f_{X_1}(\partial_w)w^m$ lies in the **open left half-plane**. We include the argument because it controls all intermediate latitudes, not just the two ends of the band.

The elementary product for the cosine gives
\[
          f_{X_1}(z)=\prod_{j\ge0}
             (1+a_j(2z+z^2)),\qquad
                    a_j=4X_1^2/[\pi^2(2j+1)^2].
\]
For instance the product follows from the sine product at twice the argument divided by that at the original argument. Equivalently one obtains it by taking the locally uniform limit of the even polynomials $[(1+w/(2n))^{2n}+(1-w/(2n))^{2n}]/2$ for $\cosh w$. Their pairs of zeros are $\pm 2ni\tan((2j+1)\pi/(4n))$ for $0\le j<n$. The reciprocal squared moduli are bounded by $4/(\pi^2(2j+1)^2)$, giving the asserted product on compact sets.

Each quadratic factor has both roots strictly in $\Re z<0$. Factor it into two terms $1+a z$ with $\Re a>0$, allowing different complex values of $a$. The operation $p\mapsto p+a p'$ preserves roots in the closed left half-plane. At a point in the closed right half-plane away from old roots, $\Re(p'/p)\ge0$ by summing over roots, whereas $\Re(-1/a)<0$. On the imaginary axis an existing root drops in multiplicity by one and there is no new root. The infinite tail product, applied as a differential operator to $w^m$, gives a monic polynomial with all roots in the closed left half-plane by coefficient convergence from finite products. Now apply the first $m$ linear factors, reserved before taking the limit. They remove every possible imaginary-axis root. This proves the claim.

Consequently $P(s,X_1)$ has only upper half-plane roots in $s$ and $P(0,X_1)>0$ by the positive coefficients of $f_{X_1}$. With the continuous argument starting at zero,
\[
       \Psi(s,X_1)=s+\arg P(s,X_1),\qquad
       \partial_s\Psi
               =1+\sum_{\zeta:P(\zeta,X_1)=0}
                       \frac{\Im\zeta}{|s-\zeta|^2}>1.            \tag{C7}
\]
The phase is odd in $s$. In particular the real zero levels $\Psi=\pm3\pi/2$ are simple and satisfy $|s|\le3\pi/2$ for **all** $X_1\ne0$. Call the positive level root $b(X_1)$ for $X_1>0$.

For small positive $X_1$, the six simple roots of the limiting degree-six normal polynomial (C6), after setting $s=\eta X_1$, have slopes
\[
       \eta=\pm\tan(\pi/12),\quad \pm1,\quad\pm\tan(5\pi/12).
\]
Taylor division by $X_1^6$ and the implicit theorem give these six actual real branches near zero. There are no additional roots between them or between the innermost pair, by uniform convergence with a derivative on a fixed compact interval of rescaled slopes and simplicity of every limiting root. Thus the second positive level $3\pi/2$ indeed gives $b(X_1)=X_1+O(X_1^2)$. There is an additional positive and an additional negative level **inside** the selected two walls.

For large $|X_1|$, the highest coefficient of $P$ in $X_1^{2m}$ is the positive constant $m!2^m/(2m)!$. Division by $(1+X_1^2)^m$ yields, on bounded $s$, this constant plus $O(X_1^{-2})$, with the same estimate for fixed $s$ derivatives. Hence
\[
            b(X_1)=3\pi/2+O(X_1^{-2}),\qquad
            b'(X_1)=O(X_1^{-3}).                                \tag{C8}
\]
On compact positive intermediate intervals (C7) gives regularity and a uniform simple-root bound.

### 2.3. Stability in actual spherical coordinates

Consider any real analytic field $H$ even in $x$ and $y$, for which $H/\lambda$ with $\lambda>0$ equals $\Re W_R$ plus an error of size at most $R^{-2}$ through order $m+3$ on $|s|\le9$. Here it suffices to control the error in ordinary Cartesian derivatives and in one angular derivative in $\widehat X$ on the sphere, all with their indicated fixed radial derivatives. Suppose also the error vanishes to order $m+1$ at the entire circle. These conditions will be arranged below. Write $t=\widehat X_1$ and use the latitude parameter $Y=Rt$ on each ray, so that $X_1=(1+s/R)Y$.

For $Y>0$ bounded away from zero, normalize the radial equation by dividing by $(1+Y^2)^m$. The difference from $\Re(e^{is}P(s,Y))/(1+Y^2)^m$ is $O(1/R)$ with its first $s$ derivative on $|s|\le 8$, uniformly up to $Y=R$, by (C4) and the polynomial degree. The limiting roots $\pm b(Y)$ have a uniform nonvanishing normalized derivative here by (C7)–(C8) and compactness. The simple-root construction gives two real roots within $O(1/R)$ of these, uniformly. They vary analytically in spherical coordinates, including at the poles of the $x$ axis by the coordinate-free simple-root theorem. Their spherical first derivatives are bounded by $C R$. Indeed the derivative of the normalized polynomial with respect to $Y$ is bounded there, and the error satisfies the same needed bound on angular derivatives after division.

At $Y=0$ use a fixed small latitude patch with coordinates $(Y,\varphi)$ where $(z,y)=\rho(\cos\varphi,\sin\varphi)$. Substitute $s=\eta Y$ and divide by $Y^m$. The equation extends analytically by the assumed vanishing and (C6), with simple slope roots $\pm 1$ at $Y=0$, and is $O(1/R)$ close in $C^1$ on compact slope intervals to the limiting divided equation. For the division estimate use the Taylor integral remainder in the two transverse variables. The change to fixed $(s,Y,\varphi)$ has bounded transverse derivatives there, and the necessary angular bound follows either from the stated error estimates or directly from the spherical estimates below. Thus the two roots match the previous choices on the overlap. They cross with signed slope $+1$ and $-1$ and have $O(R)$ spherical gradient through the seam. The same argument gives the additional interior zero curves in a small one-sided collar by taking slopes $\pm\tan(\pi/12)$.

Choose the smaller root for $A$ on $t>0$ and the larger there for $B_0$, and continue the signed branches through $t=0$. Evenness in $x$ exchanges the two analytic walls, and evenness in $y$ gives $B_0=T_0 A$. Their bounded star interiors are connected, their full boundaries are analytic embedded spheres and their own exteriors and common exterior are connected. The gradients of the radius functions at the seam have length $R$ with opposite signs, giving orthogonal crossing. The full gradient bounds imply $\widehat X\cdot\nu\ge c>0$. All rays $t>0$ have a positive interval in $Q$, and the region between the two graphs is connected. Its volume is at least $c R^2$ by taking $t>1/2$. We record the inclusions, uniform under the stated errors, with $D=R^{1/3}$,
\[
 \begin{split}
  Q&\subset
    \{\, t>0,\ |s|<3\pi/2+C/R\,\},\\
  Q&\supset
    \{\, t>D/R,\ |s|<3\pi/2-C(D^{-2}+R^{-1})\,\}.
 \end{split}                                                      \tag{C9}
\]
The upper bound follows from $b(Y)\le3\pi/2$ and the uniform perturbation, including the small-slope patch. The lower bound uses (C8). In particular the crossing is not a zero-separation limit of two concentric spheres.

## 3. Two high-frequency facts with explicit tails

Let $j_\ell,y_\ell,h_\ell=j_\ell+i y_\ell$ be the usual spherical Bessel, Neumann and outgoing Hankel functions at unit frequency. Write
\[
              \mathcal H_\ell(r)=r^2|h_\ell(r)|^2 .
\]
We use
\[
 \mathcal H_\ell(r)
  =\sum_{k=0}^{\ell}
       \frac{\binom{2k}k}{4^k}
       \prod_{j=1}^k\frac{\ell(\ell+1)-j(j-1)}{r^2},
 \qquad
   \frac{d}{dr}\arg h_\ell(r)=\mathcal H_\ell(r)^{-1}.              \tag{C10}
\]
For the first identity, $w=r h_\ell$ solves $w''+(1-\ell(\ell+1)/r^2)w=0$. With $q=1-\ell(\ell+1)/r^2$, its squared modulus obeys $H'''+4q H'+2q'H=0$. The elementary outgoing formula
\[
       r h_\ell(r)=(-i)^{\ell+1}e^{ir}
           \sum_{j=0}^{\ell}
                 \frac{(\ell+j)!}{j!(\ell-j)!}(i/(2r))^j
\]
follows by coefficient substitution with outgoing normalization. Thus the squared modulus is an even polynomial in $1/r$ starting at one. The third-order equation gives successive coefficient ratios $(2k-1)(\ell(\ell+1)-k(k-1))/(2k)$, proving (C10). The phase formula follows from the Wronskian $j_\ell y_\ell'-j_\ell' y_\ell=1/r^2$ fixed at infinity. Since $h_\ell$ starts with phase $-\pi/2$ at zero and $\mathcal H_\ell$ decreases,
\[
                  |j_\ell(r)|\le \mathcal H_\ell(r)^{-1/2}.       \tag{C11}
\]
Indeed the phase advance is at most $r/\mathcal H_\ell(r)$.

### 3.1. A cut just beyond the turning point

Let the continuously varying radius and a fixed even integer $L$ satisfy
\[
 \begin{split}
    T&\le R\le T+T^{1/3}(\log T)^{1/2},\\
    M_T&=T^{1/3}(\log T)^{2/3},\qquad
    L=2\left\lceil (T+A_0 M_T)/2\right\rceil .
 \end{split}                                                      \tag{C12}
\]
Here $A_0$ is a sufficiently large fixed constant. Given a fixed arbitrarily large $J$ we can arrange, uniformly on $|r-R|\le 12$,
\[
 \begin{split}
   \mathcal H_\ell(r)&\ge T^{2J+6}
                   &&(\ell\ge L-A_0 M_T/4),\\
   \mathcal H_\ell(r)&\le T^{C(A_0)}
                   &&(0\le\ell\le L).
 \end{split}                                                      \tag{C13}
\]
For the lower bound it suffices by monotonicity in degree to take the first indicated degree. Use the single term
$k=\lfloor c\sqrt{A_0}\, T^{2/3}(\log T)^{1/3}\rfloor$ in (C10), for a small absolute $c>0$. Every factor of its product is at least $1+c' A_0 T^{-2/3}(\log T)^{2/3}$ for large $T$, and $\binom{2k}k/4^k\ge1/(2k+1)$. This gives a power of $T$ whose exponent tends to infinity with $A_0$. For the upper bound take $\ell=L$ and write $\Lambda=L(L+1)$. The logarithm of the product is at most
\[
           k\log(\Lambda/r^2)-\frac{k(k^2-1)}{3\Lambda}
                 \le C(1+A_0)^{3/2}\log T,
\]
by $\log(1-u)\le -u$ and maximizing the cubic upper bound. Summing the terms proves (C13).

We will use the freedom in $J$ before fixing $A_0$. Any fixed number of radial derivatives causes only polynomial losses for degrees of order $T$. This follows from the recurrence $r j_\ell'=\ell j_\ell-r j_{\ell+1}$, with the same recurrence for $h_\ell$, or from (C10) and the radial equation. For upper bounds on a fixed number of neighboring degrees the upper estimate remains true with an increased $C(A_0)$. Angular derivatives of normalized harmonics cost only fixed powers of the degree by the rotation generators and the addition formula. In particular by (C11) the regular tail beyond the cut can be made smaller than any prescribed fixed negative power in any prescribed fixed number of derivatives. To check the infinite part take $\ell>C_0 T$ with a sufficiently large absolute $C_0$. The last term of (C10) gives
\[
  \mathcal H_\ell(r)^{1/2}\ge (2\ell-1)!!/r^\ell
                                          \ge(\ell/(e r))^\ell.   \tag{C14}
\]
Thus the regular tail there decreases faster than geometrically, even after multiplying by fixed powers of the degree. These bounds also apply to the absolute sum of angular Fourier coefficients at $x=0$, costing at most an additional factor $2\ell+1$ per degree.

### 3.2. A full complex jet inverse far beyond the cut

Fix a positive integer $p_0$ divisible by four with $p_0>N$. In the source plane $x=0$, write $(z,y)=r(\cos\varphi,\sin\varphi)$. A function even in $y$ has cosine frequencies $n\ge0$. For each such frequency use the degrees
\[
       Q_n=\lceil T\rceil+n,\qquad
       \ell_j(n)=n+2D_0 Q_n j,\qquad 1\le j\le p_0+1,              \tag{C15}
\]
where $D_0$ is a sufficiently large fixed integer. They are all above the cut. Let $Z_{\ell n}$ be the real degree-$\ell$ harmonic about the $x$ axis with angular factor $\cos(n\varphi)$ and value $\cos(n\varphi)$ at $\widehat X_1=0$. It is even in $x$. The division needed to normalize its value costs only a power of the degree. In fact for the $L^2$-normalized harmonic the square of the equatorial amplitude is
\[
     \frac{(2\ell+1)(2-\mathbf 1_{n=0})}{4\pi}
       \frac{\binom{\ell+n}{(\ell+n)/2}}{2^{\ell+n}}
       \frac{\binom{\ell-n}{(\ell-n)/2}}{2^{\ell-n}},
\]
by the value of the associated Legendre polynomial at zero. This is at least $c/(1+\ell)$. The uniform bound for the normalized harmonic follows by summing the squares at each point over an orthonormal basis, a rotation-invariant sum with integral $2\ell+1$. Derivatives are bounded by the same argument applied to infinitesimal rotations, whose eigenvalues have modulus at most $\ell$. Thus the $Z_{\ell n}$ and fixed-order derivatives cost polynomial factors only.

With $\mathcal D=r\partial_r$, the complex response matrix
\[
     M_{qj}^{(n)}
         =\left.(\mathcal D/(D_0 Q_n))^q
                    \frac{h_{\ell_j(n)}(r)}{h_{\ell_j(n)}(R)}
                                                \right|_{r=R},
           \qquad 0\le q\le p_0,                                \tag{C16}
\]
is uniformly invertible for all these $T,R,n$. Moreover its inverse has imaginary part $O(e^{-c Q_n})$. We give details, since a complex inverse of bounded size alone would not bound the real response to the large other quadrature.

Let $\ell=\ell_j(n)$. The logarithmic derivative is given by
\[
     \frac{\mathcal D h_\ell}{h_\ell}
          =-1-\mathbb E k+i\,r/\mathcal H_\ell(r),
\]
where $k$ has probabilities proportional to the positive terms of (C10). On $|r-R|\le12$, $\mathbb E k/\ell$ is uniformly as close to one as desired by choosing $D_0$ large. Indeed for $1\le k\le (1-\epsilon)\ell$ the consecutive ratio of the term at $k-1$ to the term at $k$ is at most $2r^2/(\epsilon\ell^2)$. Taking it below $1/2$ makes the total probability below $(1-2\epsilon)\ell$ exponentially small. The imaginary part is exponentially small by (C14). The equation $\mathcal D^2 h_\ell+\mathcal D h_\ell+(r^2-\ell(\ell+1))h_\ell=0$ and its successive derivatives therefore give
\[
        \frac{\mathcal D^q h_\ell}{\ell^q h_\ell}
           =(-1)^q+O_{p_0}(\epsilon+\ell^{-1}+r^2/\ell^2),
       \qquad
        \left|\Im\frac{\mathcal D^q h_\ell}{\ell^q h_\ell}\right|
                  \le C e^{-c\ell}.
\]
For the induction, $\mathcal D^a(r^2)=2^a r^2$, so all differentiated coefficients are real and the complex part only propagates from the first derivative. After scaling, the limiting columns have entries $(-2j-n/(D_0 Q_n))^q$. These form a Vandermonde family with separators two and shift in a compact interval. First choose $\epsilon$ small, then $D_0$ large, then $T$ large to obtain the inverse bound. Conjugating the inverse identity gives the claimed exponentially small imaginary part.

For all the radii of the fixed annulus, (C10) and integration of the phase and modulus also yield, for every fixed $q$,
\[
 \begin{split}
  |\partial_r^q(h_\ell(r)/h_\ell(R))|
          &\le C_q(1+\ell)^{C_q}e^{C\ell/T},\\
  |\Im\partial_r^q(h_\ell(r)/h_\ell(R))|
          &\le C_q e^{-c\ell}.
 \end{split}                                                       \tag{C17}
\]
Here the polynomial and $e^{C\ell/T}$ factors can be absorbed into the exponential smallness from (C14) in the second estimate. This proves the needed bounds at the actual displaced radii.

## 4. The unit plane and the unpaid large quadrature

### 4.1. Simultaneous real and imaginary data

Use the exact unit plane in
\[
 \begin{split}
    U_{\rm base}
        &= e^{iz}
       -\sum_{\substack{\ell\le L\\\ell\ {\rm even}}}
                    (2\ell+1)i^\ell h_\ell(r)P_\ell(\widehat X_z)
                 +a\,i^L h_L(r)P_L(\widehat X_z)
                 +\lambda W_R,\\
    \lambda&=T^{-20},\qquad |a|\le1 .
 \end{split}                                                       \tag{C18}
\]
Here $P_\ell$ denotes a Legendre polynomial. The real part in excess of $\lambda\Re W_R$ is
\[
        E_{\rm reg}
           =\sum_{\substack{\ell>L\\\ell\ {\rm even}}}
                  (2\ell+1)i^\ell j_\ell(r)P_\ell(\widehat X_z)
                          +a\,i^L j_L(r)P_L(\widehat X_z).         \tag{C19}
\]
This follows from the plane expansion, obtained also by Legendre projection of $e^{irt}$ and the Rodrigues formula for $P_\ell$. Only the outgoing correction has been modified in (C18). In particular the large $y_\ell$ terms in the imaginary part have not been discarded.

Seek
\[
    V_{\rm jet}=
        \sum_{n\ge0}\sum_{j=1}^{p_0+1}
              u_{jn}\frac{h_{\ell_j(n)}(r)}{h_{\ell_j(n)}(R)}
                         Z_{\ell_j(n),n}(\widehat X),\qquad
    U=U_{\rm base}+V_{\rm jet} .                                  \tag{C20}
\]
On $x=0$ require the $r$ derivatives through $p_0$ at $r=R$ of $U$ to agree with those of
\[
              \lambda\left[(1+i)\Re W_R+i(r-R)^{p_0}\right].     \tag{C21}
\]
This includes the zeroth derivative. Expand the desired difference of (C21) and (C18) in all cosine orders and apply the scaled rows of (C16). Solve exactly by the corresponding complex matrices. The field $V_{\rm jet}$ is even in $x$ and $y$ and involves a single coefficient vector for the two quadratures.

For clarity we verify the full convergence and the smallness needed in §2.3. All bounds also hold after one derivative in the scalar $a$, since the construction so far is affine in it.

1. For $0\le n\le C_0 T$ the imaginary data in the scaled rows are bounded by $T^{C(A_0,p_0)}$. This follows from (C13), the omitted high regular plane terms, and the fixed-degree polynomial bounds for $W_R$. The real data are bounded by $C T^{-J+C(p_0)}$ by (C19) and (C11)–(C14). The exponent loss in this last bound does not increase with $A_0$. By (C16),
\[
      |\Re u_{jn}|\le C T^{-J+C(p_0)}+
                          C e^{-cQ_n}T^{C(A_0,p_0)},\qquad
      |\Im u_{jn}|\le C T^{C(A_0,p_0)} .
\]
The first term controls the response to the regular tail. The second controls leakage from the much larger imaginary data.
2. For $n>C_0 T$, where $C_0$ is a sufficiently large absolute constant independent of $T$, all finite modes in the data have disappeared. The plane contributes only degrees $\ell\ge n$. The absolute sums of the data and hence the sizes of both parts of all $u_{jn}$ are bounded by
$C(1+n)^C(C_1T/n)^n$ with $C_1$ absolute, increasing $C_0$ as needed. Indeed $\ell$-degree polynomial factors from derivatives and Fourier projections are absorbed by summing the geometric majorant from (C14) for $\ell\ge n$. The matrix inverse is uniformly bounded. This estimate dominates the factor $e^{C\ell_j(n)/T}$ in (C17) for large $T$. In particular the sums of the resulting terms above $C_0 T$ are exponentially small on the annulus with any fixed number of derivatives.
3. The real part of each term in (C20) uses the product of the real coefficient with the real radial part minus the product of the imaginary coefficient with the imaginary radial part. By (C17) the latter part is exponentially small after any fixed polynomial loss. In the first range the factor $e^{C\ell_j(n)/T}$ is bounded by a fixed constant depending on $D_0,p_0,C_0$. Summing over the first range and using (C19), one obtains, for any specified fixed number of Cartesian and spherical derivatives,
\[
     \|\Re U-\lambda\Re W_R\|_{C^q(|r-R|\le 9)}
           \le C T^{-J+C(p_0,q)}+
                     C e^{-cT} T^{C(A_0,p_0,q)} .                \tag{C22}
\]
Take $q\ge m+4$ and increase it if needed to control all indicated angular derivatives. Choose $J$ so large that this error is smaller than $\lambda R^{-2}$ and that the later residual estimates hold for $B$. Only then fix $A_0$, and finally take $T$ sufficiently large. Thus (C22) applies to the real walls despite the size of the other phase.

For each fixed $T$ the series continues normally on every compact set with $r>0$, and defines outgoing data outside every centered ball of positive radius. To see this for arbitrary compact radii, (C10) bounds the real radial ratio by $\max(1,(R/r)^{\ell+1})$ up to a fixed factor. The second coefficient range decreases supergeometrically in $n$, while $\ell_j(n)=O_T(1+n)$. Complex continuation on compact subannuli follows also from the elementary outgoing polynomial in §3. Its absolute size after multiplication by $r e^{-ir}$ at complex $1/r$ bounded by $1/r_*$ is at most the last term in absolute value at $r_*$ times $e^{r_*}$. Indeed successive terms read backwards relative to the last are bounded by $r_*^k/k!$. The denominator $|h_\ell(R)|$ is bounded below by $(2\ell-1)!!/R^{\ell+1}$ from (C14). Complex angular displacements cost at most $e^{C\ell}$ by local rotations of a real vector. The supergeometric decrease absorbs all these factors. The expansion in $1/r$ about zero therefore gives the full three-dimensional outgoing condition, including derivatives, and FF4
\[
       F_{\rm jet}=4\pi\sum_{n,j}
             \frac{(-i)^{\ell_j(n)+1}u_{jn}}{h_{\ell_j(n)}(R)}
                            Z_{\ell_j(n),n} .
\]
It has $C^0$ norm at most $C e^{-cT}$ by (C14)–(C16) and the two coefficient bounds. This also holds for its $a$ derivative. The incident wave remains exactly $e^{iz}$.

Every $r$ derivative through $p_0$ in (C21) has now been matched for all angles. In the variables $(\rho-R,x,\varphi)$, evenness in $x$ and the Helmholtz equation fix the higher normal derivatives by
\[
            \partial_x^{2j}U|_{x=0}
                 =(-1)^j(\Delta_{y,z}+1)^j U|_{x=0}.
\]
All tangential derivatives in $\varphi$ of the matched functions agree. Thus $\Re U-\lambda\Re W_R$ vanishes to order $p_0+1$ transversely, and
\[
             K-H=\lambda\Re(s+iX_1)^{p_0}
                          +O_T\big((|s|+|X_1|)^{p_0+1}\big).     \tag{C23}
\]
Here $\rho-R=s+O(X_1^2/R)$ near the seam. The leading harmonic term follows from the ordinary two-variable Laplacian in the transverse variables and the even data on $x=0$. All conclusions are uniform along the circle for each fixed design. In particular §2.3 applies to $H$. On each wall $s=\pm X_1+O_T(X_1^2)$, where the sign distinguishes the two labels. The coefficient of $X_1^{p_0}$ in $K$ there is $\lambda\,2^{p_0/2}(-1)^{p_0/4}\ne0$. This identifies the first unmatched local coefficient in the actual same field. No analytic crossing for both quadratures can be inferred from any of these finite jet agreements.

### 4.2. The scalar optical equation

For a plane plus an outgoing wave use
\[
                 \mathcal L(F)=\Im F(e_z)-\|F\|_2^2/(16\pi^2).
\]
With the convention in the question this vanishes for every true sound-soft obstacle. Indeed the net imaginary radial flux vanishes by the zero trace. On a large sphere insert the outgoing expansion. The pure outgoing term tends to $\|F\|_2^2/(16\pi^2)$ and the cross term tends to $-\Im F(e_z)$. For the latter, combine the two mixed terms after conjugation inside the imaginary part to get the leading integral of $i r(1+\omega_z)e^{ir(1-\omega_z)}F(\omega)/(4\pi)$. Averaging over longitude and integrating once by parts in $\omega_z$ leaves only the endpoint $\omega_z=1$, with value $-F(e_z)$. Lower terms tend to zero by oscillatory integration. The incident term integrates to zero on every sphere.

The FF4 of the finite corrections in (C18) other than $\lambda W_R$ is
\[
           F_0=4\pi i\left[\sum_{\substack{\ell\le L\\\ell\ {\rm even}}}
                         (2\ell+1)P_\ell(\widehat X_z)
                                  -aP_L(\widehat X_z)\right].
\]
Using $\int_{S^2}P_\ell^2=4\pi/(2\ell+1)$ gives exactly
\[
                    \mathcal L(F_0)=4\pi(a-a^2/(2L+1)).
\]
The contribution of $\lambda W_R$ has sup norm $O(T^{-7})$, and the jet term and its $a$ derivative are exponentially small. Since $\|F_0\|_2=O(T)$ and its $a$ derivative is bounded, the final optical equation is
\[
                   \mathcal L(F)=4\pi(a-a^2/(2L+1))+O(T^{-6}),
\]
with the same control after differentiation. Its derivative is strictly positive on $[-1,1]$ at large $T$. There is a unique zero with $a=O(T^{-6})$. The choice depends continuously on $R$ throughout (C12), because all series, inverse operations and estimates there are uniform and the chosen indices are fixed on the interval. This proves (C1) using $\sum_{\ell\le L,\ {\rm even}}(2\ell+1)=(L+1)(L+2)/2$.

## 5. Obtaining a second eigenmode with the right symmetry

For each of these choices restrict the real field to $Q$. It is nonzero by the transverse leading term, zero on both faces, even in $y$ and a weak Dirichlet eigenfunction at $1$. The edges are uniformly transverse for each geometry, so $Q$ is Lipschitz and the zero-trace formulation applies. The two additional simple levels between the selected branches already give sign changes in $Q$.

Let $n_R$ count Dirichlet eigenvalues **strictly below** one on $Q$ in the even-in-$y$ subspace, with multiplicity. We show
\[
                      n_R=\frac{13}{36}R^2+O(R^{4/3}).            \tag{C24}
\]
All comparisons here use the actual spherical volume, not a flat meridian approximation. Domain inclusion in (C9) applies to the even subspaces by zero extension, since each region is invariant under this reflection. For a spherical product shell $a<r<b$, $t>t_0$, putting $v=r u$ transforms the norm to $\int |v|^2\,dr\,d\omega$ and the energy to
\[
              \int\big(|v_r|^2+r^{-2}|\nabla_{S^2} v|^2\big)
                                                     \,dr\,d\omega.
\]
This uses zero radial endpoint values. The radial comparison levels are $j^2\pi^2/(b-a)^2$, $j\ge1$, and each angular level $\Lambda$ contributes between $\Lambda/b^2$ and $\Lambda/a^2$ by the variational principle.

On the hemisphere $t>0$ the angular Dirichlet spectrum in the even-$y$ sector is $\ell(\ell+1)$ with multiplicity $\ell/2+O(1)$. Indeed odd reflection across $x=0$ gives precisely the eigenfunctions odd in $x$ on $S^2$, and evenness in $y$ selects the cosine order $n$ in $\varphi$ with $\ell+n$ odd, $0\le n\le\ell$. Thus the count up to any large angular threshold $M$ is $M/4+O(\sqrt M+1)$, whether the endpoint is included or excluded. For the cap $t>D/R$ the angular eigenvalues are between those on the hemisphere and $1+C D/R$ times those eigenvalues. To see the upper inequality, shrink the polar angle from the $x$ axis by the constant factor $\arccos(D/R)/(\pi/2)$. Both radial angular lengths and the sine factors in the metric change by ratios $1+O(D/R)$, including at the pole. Pullback of the Rayleigh quotients gives the comparison without changing the reflection.

Both widths in (C9) are $3\pi+O(R^{-2/3})$ with $D=R^{1/3}$. The terms $j=1,2$ therefore contribute
\[
      R^2(1-j^2/9)/4+O(R^{4/3})
\]
each. The possible third term contributes at most $O(R^{4/3})$, and no larger radial index contributes. This proves (C24).

For fixed large $T$ the two endpoints in (C12) give different counts by (C24), because their leading difference has order $T^{4/3}(\log T)^{1/2}$. Ordered eigenvalues in this subspace vary continuously. Here are the details for the seam. Locally in $R$, on a reference chamber with radii $m_0\pm h_0$, use the radial transport
\[
           r\longmapsto m_R+(r-m_0) h_R/h_0 ,
\]
where $m_R$ and $h_R$ are the midpoint and signed half-width. The two half-widths vanish simply along the same equator. Their ratio extends smoothly and positively by division by $t$, continuously in $C^1$ in the parameter. The root constructions, compact annular series and simple divided roots prove that continuity. This transport respects $y$ reflection and is a bi-Lipschitz change of variables with first derivatives tending uniformly to those of the identity at the reference parameter. Pullback and the variational principle give continuity of every ordered eigenvalue in the even subspace. If $1$ were simple there at every parameter, the exact persistent eigenvalue given by $H$ would be the unique nearby eigenvalue at each parameter, so the count below it would be locally constant. This contradicts the endpoint counts. Choose any parameter where multiplicity is at least two. This finishes the simultaneous assertions about the geometry and chamber spectrum.

## 6. Why the imaginary residual is genuinely macroscopic

### 6.1. A bound from a complete wall to an outside sphere

Take any smooth star surface in the indicated shell, with $\widehat X\cdot\nu\ge c_0>0$ independent of $T$, and let $w$ be any outgoing exterior solution with smooth Dirichlet data $g$. Then for $|X|=R+10$,
\[
                      |w(X)|\le C T\|g\|_{L^2(\partial A)} .       \tag{C25}
\]
Here the displayed boundary symbol denotes the chosen comparison body. For a direct proof first consider the multiplier
\[
 Mw=Y\cdot\nabla w+(1-i|Y|)w,\qquad
 J=2\Re(\overline{Mw}\nabla w)+Y(|w|^2-|\nabla w|^2).
\]
Differentiation and $(\Delta+1)w=0$ give
$\operatorname{div}J=|\partial_r w-i w|^2+|\nabla_{\tan S_r}w|^2\ge0$.
The flux of $J$ on a large outer sphere tends to zero by the outgoing expansion. Hence $\int_{\partial A}J\cdot\nu\le0$, with $\nu$ directed out of the body. On the boundary
\[
 J\cdot\nu=(Y\cdot\nu)|\partial_\nu w|^2+
      2\Re\!\left(\overline{Y_{\tan}\cdot\nabla_{\tan}g+(1-ir)g}
                                                 \,\partial_\nu w\right)
                    +(Y\cdot\nu)(|g|^2-|\nabla_{\tan}g|^2).
\]
Since $Y\cdot\nu\ge c T$, Cauchy–Schwarz gives
$\|\partial_\nu w\|_2\le C\|g\|_{H^1}$, with norms on the wall.

For the $L^2$ version (C25), take the free Green function $G_X(Y)=e^{i|X-Y|}/(4\pi|X-Y|)$ and solve the exterior outgoing problem with data $-G_X$ on the wall. The ordinary exterior Dirichlet solution exists for every smooth bounded obstacle with connected exterior. The point is at distance at least four and the area is $O(T^2)$ by the radial normal bound. Thus $\|G_X\|_{H^1(\partial A)}+\|\partial_\nu G_X\|_2\le C T$. The estimate just proved gives the same derivative bound for the correction. Green's identity between the corrected Dirichlet Green function and $w$ represents $w(X)$ by pairing $g$ with that total normal derivative, up to orientation. The two outgoing contributions at infinity cancel. This proves (C25), with no derivative of the unknown data in the bound.

### 6.2. The surviving zonal band

For the constructed $v=U-e^{iz}$, the entire degree-$L$ term on $|X|=R+10$ is
\[
           (-(2L+1)+a)i^L h_L(R+10)P_L(\widehat X_z).
\]
The polynomial (C3) has degree at most twelve, and (C15) starts strictly above the cut, so there is no contribution from either. Its angular $L^2(S^2)$ norm is at least $c\sqrt T\,|h_L(R+10)|\ge c T^{J+5/2}$ by (C13). In particular some point has modulus at least a constant times this lower bound for the whole field by orthogonality. On either wall the actual data for $v$ are $iK-e^{iz}$. By (C25),
\[
                   c T^{J+5/2}\le C T\big(\|K\|_2+C T\big).
\]
Choosing $J$ sufficiently large proves (C2) on both walls.

For a physical replacement in the same star shell the true scattered wave has trace $-e^{iz}$, so (C25) bounds its size on the outer sphere by $C T^2$. For an outgoing field outside this sphere a degree-$\ell$ trace coefficient and its FF4 coefficient differ by the multiplier $4\pi(-i)^{\ell+1}/h_\ell(R+10)$. This follows by angular projection of the exterior equation, the outgoing condition and (C10). In the whole even band $L-A_0 M_T/4\le\ell\le L$ the physical FF4 projection thus has norm $O(T^{-J})$ per degree by (C13). The constructed coefficient at each such degree has norm at least $c\sqrt T$ by (C18). Orthogonality across at least $cM_T$ degrees gives the asserted correction size
\[
          \|\Pi_{\rm band}(F-F_{\rm physical})\|_2
                         \ge c T^{2/3}(\log T)^{1/3}.             \tag{C26}
\]
This bound alone is smaller than the total far norm in order. It quantifies a specific missing direction and cannot be read as a universal positive relative lower bound.

## 7. A direct calculation on the true obstacle, including the non-grazing radiation

There is a substantially stronger test than (C26). For the actual scattered field of $A$ driven by the original unit plane, denote its FF4 by $F_A$. For the above family we will prove
\[
       \boxed{\displaystyle
           \frac{\|(I-T_0)F_A/2\|_2}{\|F_A\|_2}\ \longrightarrow\ \frac12,
       \qquad
           \frac{\|F-F_A\|_2}{\|F_A\|_2}\ \longrightarrow\ 1 .}     \tag{C27}
\]
The operator $T_0$ on functions means composition with the half-turn. The same correction ratio holds for $B_0$. In particular erasing the large response of (C26) alone would leave a macroscopic failure. We first prove an estimate for actual physical scattering on a class of varying smooth obstacles. It does not use the outgoing ansatz of §§2–4.

### 7.1. A strong far-field formula for varying normal graphs

Let $\mathcal K$ be a fixed bounded convex body containing zero in its interior, with smooth positively curved boundary $\Gamma$. Parametrize the boundary by its unit outer normal $n\in S^2$, writing $Y(n)$ for the position, $\kappa(n)>0$ for the Gaussian curvature and $dS_\Gamma=\kappa(n)^{-1}dn$. Let $D$ be the orthogonal projection of $\mathcal K$ onto $d^\perp$, where $d$ is the unit incident direction. Use the Fourier convention
\[
                    g(\xi)=2i\int_D e^{-i\xi\cdot x}\,dx .
\]
Consider legal smooth obstacles with entire boundaries
\[
           Y_R(n)=R Y(n)+a_R(n)n,\qquad
           \|a_R/R\|_\infty\to0,\qquad
           a_R/\sqrt R\to0\quad\text{in measure}.                \tag{C28}
\]
Assume the boundary transport is one-to-one, with area density relative to $R^2dS_\Gamma$ bounded above uniformly, and that the physical radial normal component has a fixed positive lower bound. No curvature bound on these actual obstacles is used. The last input is strong convergence of the **phase** only,
\[
                   e^{2i(d\cdot n)a_R(n)}\longrightarrow Z(n)
                                  \quad\text{in }L^2(S^2).         \tag{C29}
\]
In particular the hypotheses allow uniformly bounded displacements with jumps in their limiting normal-coordinate function, provided the actual graphs are smooth with the stated geometric bounds. There is no derivative convergence requirement on $a_R$.

Write $F_R$ for the actual FF4 of this obstacle, $h_\mathcal K(z)=\max_{Y\in\mathcal K}z\cdot Y$, $\omega_\perp=\omega-(d\cdot\omega)d$, and $n_+(\omega)=(\omega-d)/|\omega-d|$. Then
\[
 \begin{split}
     F_R/R &= D_R^+ + E_R + o_{L^2(S^2)}(1),\\
     D_R^+(\omega)&= R\,\mathbf1_{\omega\cdot d>0}
                       \sqrt{\omega\cdot d}\,g(R\omega_\perp),\\
     E_R(\omega)&=-2\pi\,
          \frac{Z(n_+(\omega))}{\sqrt{\kappa(n_+(\omega))}}
                         \exp(-iR h_\mathcal K(\omega-d)).
 \end{split}                                                       \tag{C30}
\]
Both terms have squared norms tending to $16\pi^2 |D|$. The value at the single direction $\omega=d$ in the reflected term need not be specified. The formula controls the full norm, including the forward region. It will be proved using exact interior tests to select the two orientations of a ray. This is different from inferring a uniform physical optics approximation on the perturbed boundary.

### 7.2. The data forced from inside the material

Denote by $q_R$ the true outward normal derivative of the total, and define
\[
     \mu_R(n)=q_R(Y_R(n))\frac{dS_R}{R^2 dS_\Gamma},\qquad
     y_R(n)=Y_R(n)/R,\qquad
     m_R(n)=\mu_R(n)e^{-i d\cdot Y_R(n)} .
\]
The multiplier proof of §6.1 for the true scattered field with boundary data $-e^{id\cdot X}$ gives $\|q_R\|_{L^2(dS_R)}\le C R$. Indeed all radii are comparable to $R$, the normal component is bounded below and the area is $O(R^2)$. Thus $\|\mu_R\|_{L^2(dS_\Gamma)}\le C$ by the upper bound on the area density. Zero extension of the total into the solid has distributional Helmholtz source $q_R\,dS_R$, by Green's identity. Using the outgoing fundamental solution with $(\Delta+1)G_0=-\delta_0$, one has exactly
\[
 \begin{split}
  F_R(\omega)&=-R^2\int_\Gamma
                  \mu_R(n)e^{-i\omega\cdot Y_R(n)}dS_\Gamma,\\
  e^{id\cdot X}&=\int_{\partial A_R}
           G_0(X-Y)q_R(Y)\,dS_Y\qquad(X\text{ in the material}),\\
  G_0(X)&=e^{i|X|}/(4\pi |X|).
 \end{split}                                                       \tag{C31}
\]
The second line holds in the material regardless of any Dirichlet eigenvalues inside. It expresses the actual plane by its true full-wall layer. In particular $|F_R(d)|\le C R^2$ and the optical identity gives $\|F_R/R\|_2\le C$.

For a smooth family $b_\omega$ supported on a fixed compact subset of the interior of $\mathcal K$, define
\[
 \begin{split}
 A_{\omega,R}(y)
   &=R^{-1} e^{iR\omega\cdot y}
         \int G_0(X-Ry)b_\omega(X/R)e^{-i\omega\cdot X}\,dX,\\
 B_\omega(y)&=\int_0^\infty b_\omega(y+t\omega)\,dt .
 \end{split}
\]
Only a local compact patch of $\omega$ is needed at a time. Uniformly for $y$ near $\Gamma$,
\[
       A_{\omega,R}(y)=\tfrac i2 B_\omega(y)+O_{C^j}(1/R)
                  \quad\text{for every fixed }j.                 \tag{C32}
\]
The derivatives in (C32) are in the independent variables $\omega,y$. No derivatives of the physical boundary are involved. To check it, insert $X=Ry+Rt\theta$ to get
\[
       \frac R{4\pi}\int_0^\infty t\,dt
                  \int_{S^2} b_\omega(y+t\theta)
                            e^{iRt(1-\omega\cdot\theta)}d\theta .
\]
Here $t$ lies in a compact positive interval. The circle average of the smooth amplitude at latitude $\omega\cdot\theta=v$ is smooth up to $v=\pm1$, by Taylor expansion and cancellation of odd transverse terms. Its derivatives of each fixed order in all variables are uniformly bounded, using a smooth local rotation taking the pole to $\omega$. Integrate twice by parts in $v$. The first endpoint at $v=1$ gives $2\pi i b_\omega(y+t\omega)/(Rt)$, and the first endpoint at $v=-1$ gives a factor $e^{2iRt}$ that integrates rapidly to zero in $t$. The remaining terms give (C32) also after the indicated derivatives.

By (C28) every such scaled compact set is inside the physical material for large $R$. This follows from the uniform normal graph displacement and the one-sided star interior. Applying (C31) to the volume test gives
\[
 \int_\Gamma \mu_R(n)e^{-i\omega\cdot Y_R(n)}
                         A_{\omega,R}(y_R(n))\,dS_\Gamma
       =\int_{\mathcal K} b_\omega(x)e^{iR(d-\omega)\cdot x}\,dx .
                                                                    \tag{C33}
\]
At $\omega=d$, $B_d$ on the boundary is the forward integral along an incoming line on $n\cdot d<0$ and zero on $n\cdot d>0$. Every smooth test compactly supported on the former patch can be realized as $B_d$ there. Use projection on $d^\perp$ to label the lines and put a smooth axial density of integral one in a short interior part of each chord. The chords have uniformly positive length over a compact subset of incoming directions. Then
\[
          \int b_d(x)\,dx=\int_{n\cdot d<0}
                                     (-n\cdot d)B_d(Y(n))\,dS_\Gamma .
\]
Using $y_R\to Y$ and the $L^2$ bound in (C33) proves
\[
             m_R \rightharpoonup 2i(n\cdot d)
                        \quad\text{on }n\cdot d<0 .               \tag{C34}
\]
For $\omega$ away from $d$ the right hand side of (C33) is $O(R^{-M})$ for every fixed $M$, by integration by parts in $x$. We will use that fact twice, to separate the two possible endpoint contributions.

### 7.3. Separating the two orientations in an angular integral

Take a smooth test $a(\omega)$ compactly supported away from $d$, on a small patch. We may omit also $-d$ by density. Define
\[
       \phi_+(\omega)=h_\mathcal K(\omega-d),\qquad
       \phi_-(\omega)=-h_\mathcal K(d-\omega),\qquad
       n_\pm(\omega)=\pm(\omega-d)/|\omega-d|.
\]
For either sign, the gradient of the homogeneous support expression with respect to its ambient argument $\omega$ is $Y(n_\pm)$. In the phase
$\phi_\pm(\omega)-\omega\cdot Y(n)$ the stationary points on $S^2_\omega$ therefore require $Y(n)$ on the line $Y(n_\pm)+\mathbb R\omega$. There are exactly two endpoints on the strictly convex boundary, separated on compact direction patches, since
\[
                      \omega\cdot n_\pm=\pm\beta,\qquad
                      \beta=|\omega-d|/2>0.
\]
Call $Y(n_\pm)$ the selected endpoint. At it the Hessian on the tangent plane to $S^2_\omega$ has sign $\pm$, with absolute determinant $1/(4\kappa(n_\pm))$. Indeed the support Hessian is the inverse shape operator on $n_\pm^\perp$ divided by $|\omega-d|$, composed on each side with the projection from $\omega^\perp$ to $n_\pm^\perp$ and its transpose, and with the overall sign. The projection has absolute determinant $\beta$. This follows directly by differentiating the Gauss map inverse $Y(n)$, and at this critical endpoint the two ambient first derivatives cancel, so there is no further sphere curvature term.

For each sign choose $b_\omega$ in (C33) on an interior part of this chord. Arrange $B_\omega=1$ in a neighborhood of the **incoming** endpoint for direction $\omega$ and $B_\omega=0$ in a neighborhood of the outgoing endpoint. For example use a smooth longitudinal bump of integral one near the chord midpoint, multiplied by a transverse bump equal to one on a smaller cylinder. The support is strictly inside the reference body, uniformly on a small compact patch. The endpoint neighborhoods and the bump vary smoothly by transversality. Thus $1-B_\omega$ selects $Y(n_+)$ for the plus test, and $B_\omega$ selects $Y(n_-)$ for the minus test. The two chords need not be the same.

We describe the angular asymptotic precisely. Write $C_\omega=1-B_\omega$ for the plus sign and $C_\omega=B_\omega$ for the minus sign. Consider
\[
  J_R(n)=R\int a(\omega)\,[C_\omega(y_R(n))+O_{C^j_\omega}(R^{-1})]\,
             e^{iR(\phi_\pm(\omega)-\omega\cdot y_R(n))}\,d\omega. \tag{C35}
\]
The errors from (C32) have uniform derivatives of every fixed order with respect to $\omega$ at fixed $n$. With $\omega_n=d-2(d\cdot n)n$,
\[
 \begin{split}
 J_R(n)={}&
 \mathbf1_{\{\pm n\cdot d<0\}}
      (\pm 4\pi i)\sqrt{\kappa(n)}\,a(\omega_n)
      e^{-id\cdot Y_R(n)}
      e^{2i(d\cdot n)a_R(n)}
      +o_{L^2(dS_\Gamma)}(1).
 \end{split}                                                       \tag{C36}
\]

Here are the uniformity details. At the selected endpoint the map $\omega\mapsto n_\pm$ is a smooth bijection onto the corresponding open hemisphere, with inverse $\omega_n$. Compactness and the nonsingular Hessian give the uniform stationary phase formula there, also for the nearby parameter $y_R(n)$ in place of $Y(n)$. For clarity, in a small chart about the critical point the Taylor integral Hessian is definite. Its smooth positive square root after multiplying by the sign gives local coordinates in which the phase is its critical value plus or minus $|z|^2/2$. The area Jacobian at the critical point is the inverse square root of the absolute determinant just computed. Integration in $|z|^2/2$ of the smooth angular average, twice by parts, gives $(\pm2\pi i)/R$ times that Jacobian times the amplitude at the critical point, with $O(R^{-2})$ remainder. All these bounds are uniform on sufficiently small compact charts. Away from the selected critical region the other possible stationary endpoint has an entire neighborhood killed by $C_\omega$ for large $R$. The remaining phase gradient is bounded below off these neighborhoods and integration by parts applies. One may partition the compact parameter and angle sets into these charts, extending the test by zero past its support.

The critical value of $\phi_\pm-\omega\cdot Y(n)$ is $-d\cdot Y(n)$. Its derivative in the varying observation parameter $y$ is $-\omega_n$. Thus after multiplication by $R$ the perturbed value is
\[
        -R d\cdot Y(n)-a_R(n)\omega_n\cdot n
                                    +O(|a_R(n)|^2/R).
\]
The last error in the exponent can be discarded in $L^2$, because by (C28) it tends to zero in measure and both exponentials have modulus one. Using $\omega_n\cdot n=-d\cdot n$ gives exactly the two exponentials in (C36). The smooth leading amplitude changes by $o(1)$ uniformly.

Finally, the error amplitude $O_{C^j_\omega}(R^{-1})$ in (C35) need not vanish at the other endpoint. After multiplication by $R$ it is bounded in every fixed angular derivative. For each $\omega$ the two stationary endpoints form a finite set of $n$ of measure zero. By Fubini, for almost every fixed $n$ the stationary set of the limiting phase has angular measure zero. Remove a neighborhood of this set of arbitrarily small area. Off it, integration by parts gives convergence to zero since $y_R(n)\to Y(n)$, while on it the absolute integral is bounded by a constant times its area. The integrals are uniformly bounded, so dominated convergence gives an $o(1)$ error in $L^2(dS_\Gamma)$. This avoids any nondegeneracy assumption at the other endpoint. It proves (C36).

### 7.4. Weak projections exhaust the entire norm

For the minus sign take $C_\omega+O(R^{-1})=2A_{\omega,R}/i$ in (C35). By (C33) the integral of $\mu_R J_R$ is $o(1)$. By (C36) the weak limit of $m_R e^{2i(d\cdot n)a_R(n)}$ is zero on $n\cdot d>0$. Indeed the factors $\sqrt\kappa\, a(\omega_n)$ span all compactly supported smooth tests there except possibly at the single pole, which does not affect the weak limit by the uniform mass bound. By (C29), $|Z|=1$ almost everywhere, and multiplication by the converging phases passes through weak $L^2$ limits of bounded sequences. For a fixed test this follows first for bounded tests by strong convergence, then for general $L^2$ tests by approximation. Hence
\[
                m_R \rightharpoonup 0\quad(n\cdot d>0).            \tag{C37}
\]
Together with (C34) this determines the weak limit on the entire boundary.

For the plus sign take $C_\omega+O(R^{-1})=1-2A_{\omega,R}/i$. By (C31) and (C33),
\[
 \begin{split}
    \int a(\omega)e^{iR\phi_+(\omega)}F_R(\omega)/R\,d\omega
       &=-\int_\Gamma \mu_R(n) J_R(n)\,dS_\Gamma+o(1)\\
       &\longrightarrow
          8\pi\int_{n\cdot d<0}
                 (n\cdot d)\sqrt{\kappa(n)}\,a(\omega_n)
                                                 Z(n)\,dS_\Gamma\\
       &=-2\pi\int a(\omega)
                    Z(n_+(\omega))/\sqrt{\kappa(n_+(\omega))}\,d\omega .
 \end{split}                                                       \tag{C38}
\]
The last line uses $d\omega=4|n\cdot d|\,dn$ for the reflection map, by direct spherical differentiation. The sign includes the minus in the first line of (C31). Since $\|F_R/R\|_2$ is bounded, (C38) gives weak convergence after phase removal on the whole sphere by density, not just on a single test patch.

At the forward direction, (C34) and (C37) give $F_R(d)/R^2\to 2i|D|$. More generally for $\xi\in d^\perp$ fixed put
$\omega_R(\xi)=\xi/R+\sqrt{1-|\xi|^2/R^2}\,d$. Then
\[
                F_R(\omega_R(\xi))/R^2\longrightarrow g(\xi),     \tag{C39}
\]
since $(\omega_R(\xi)-d)\cdot Y_R(n)\to \xi\cdot Y(n)$ uniformly, and projection from the illuminated boundary onto $D$ has Jacobian $-n\cdot d$. The scaled expressions on the left have a uniform bound on compact $\xi$ sets by (C31).

Now the optical identity in the convention (C1) gives $\|F_R/R\|_2^2\to32\pi^2|D|$. The reflected function $E_R$ in (C30) has squared norm $16\pi^2 |D|$ by the change of variables in (C38), and
\[
 \|D_R^+\|_2^2=\int_{|\xi|<R}|g(\xi)|^2d\xi
                           \longrightarrow16\pi^2 |D|
\]
by the hemisphere area element and two-dimensional Plancherel. The mixed product of $E_R$ with $D_R^+$ tends to zero because the latter concentrates in shrinking caps and the former is uniformly bounded. Pairing $F_R/R$ with $E_R$ converges to the squared norm of $E_R$ by (C38). Pairing it with $D_R^+$ converges to the limiting squared norm of $D_R^+$ by (C39) on compact $\xi$ sets and the $L^2$ tail bound on $g$ for the rest. Expanding the squared norm of the difference proves (C30). In particular an extra diffuse term of positive limiting norm is not compatible with these hypotheses.

### 7.5. Application to the actual half-turn pair and its proposed field

Apply (C30) with the unit reference sphere. On each fixed direction $t=\widehat X_1\ne0$, (C8) and the root stability in §2.3 give
\[
            a_R^A(n)\longrightarrow-\tfrac{3\pi}{2}\operatorname{sign}(n_1),
         \qquad
            a_R^{B_0}(n)\longrightarrow
                              \tfrac{3\pi}{2}\operatorname{sign}(n_1)
\]
for the two radial offsets from $R$. The uniform radial normal and area bounds are already proved. Thus both (C28) and (C29) hold although this limiting offset jumps along the seam. The forward functions $D_R^+$ cancel in the difference. With $\beta=|\omega-d|/2$ the magnitudes of the remaining two-term difference are $4\pi|\sin(3\pi\beta)|$ to leading order in the $L^2$ formula. Covariance of the direct problem gives $F_{B_0}(\omega)=F_A(T_0\omega)$ by rotation of the actual solution and uniqueness. Consequently
\[
 \begin{split}
         \lim R^{-2}\|(I-T_0)F_A/2\|_2^2
           &=4\pi^2\int_{S^2}\sin^2(3\pi\beta)\,d\omega
             =8\pi^3,\\
         \lim R^{-2}\|F_A\|_2^2&=32\pi^3 .
 \end{split}
\]
Here $d\omega$ after azimuthal integration is $8\pi\beta\,d\beta$. This proves the first assertion of (C27).

For the second, the finite even cut in (C18) gives the same forward disk limit (C39) and its copy at $-d$. To check the normalization, take $\sin\theta=|\xi|/R$ near $d$. The elementary Legendre integral
\[
       P_\ell(\cos\theta)=\frac1{2\pi}\int_0^{2\pi}
               (\cos\theta+i\sin\theta\cos u)^\ell\,du
\]
follows by expanding the power or the generating function. For $\ell\le L$ and $\xi$ in a fixed compact set the integrand differs by $o(1)$ uniformly from $e^{i(\ell/R)|\xi|\cos u}$, since $L/R\to1$. The Riemann sum of $(2\ell+1)/R^2$ over the even degrees tends to the measure $t\,dt$ on $[0,1]$. After multiplying by $4\pi i$ this is $2i$ times the Fourier transform of the unit disk. The $a$ term and the other two outgoing corrections are negligible at this scale. Even parity of the finite cut gives the same limit at $-d$. Both caps together exhaust the norm by (C1). Therefore, in the notation of (C30),
\[
               F/R=D_R^++D_R^-+o_{L^2}(1),
\]
where $D_R^-$ is the copy of the disk profile in the opposite hemisphere. For the disk this is $D_R^+(-\omega)$. The physical field instead has the reflected term $E_R$ of exactly the same limiting norm as $D_R^-$, and their mutual product tends to zero by concentration. Subtraction proves the second limit in (C27). This identifies the large-scale error even if all the supercritical degrees in (C26) were discarded. It also shows that an adjustment that is $o(T)$ in full far norm cannot suffice for this proposal.

### 7.6. Consequences beyond this particular family

If $\mathcal K$ is invariant under the prescribed half-turn, two normal graphs related by that half-turn have the same forward term and the same support phase in (C30). For the actual scattering of one of them,
\[
     R^{-2}\|(I-T_0)F_R/2\|_2^2
       \longrightarrow
       4\pi^2\int_{n\cdot d<0}
                     |n\cdot d|\ |Z(n)-Z(T_0n)|^2\,dS_\Gamma .    \tag{C40}
\]
This application assumes (C28)–(C29) for the single family, with the same uniform normal and area conditions as before. If a sequence at those scales has exact equality, its limiting phase must agree under half-turn on the entire incoming side almost everywhere. The calculation makes no assertion of sufficiency. Equal limiting phases, or geometries with no such limit because the physical phase oscillates, are not excluded by (C40). In particular this deals with a specific high-frequency asymptotic at fixed incident wave by increasing body size, not a change of the experiment on one obstacle.
