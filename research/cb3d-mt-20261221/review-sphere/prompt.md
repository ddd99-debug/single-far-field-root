Run_id: 20261221T043309Z_e1fdf18eebf6. Statement: Let $K>0$, $d$ a unit vector and $p(X)=\exp(iK d\cdot X)$ the only incident wave with coefficient one. A legal sound-soft obstacle is a bounded nonempty path-connected open set $A\subset\mathbb R^3$ with complete compact smooth connected embedded one-sided boundary and connected own exterior $G_A=\mathbb R^3\setminus\bar A$. The true total $u_A=p+v_A$ solves $(\Delta+K^2)u_A=0$ on the whole exterior, with zero boundary and $v_A$ outgoing, with leading term $e^{iK|X|}F_A(\omega)/(4\pi|X|)$.

Let two distinct spheres of the same radius intersect transversely at a point $P$. Suppose the direction $d$ is not parallel to their line of centers. If $\partial A$ agrees locally at $P$ with the first sphere, no fixed real projection $\Re(\eta u_A)$, $|\eta|=1$, can have the jet of its local analytic continuation vanish on the second sphere at $P$ (that is, all Taylor coefficients of the restriction are zero). In particular the full complex jet cannot do so. No global containment, complete spherical collar, or aperture assumption is made.

Consequently, if two legal materials have an intersection point on the boundary of the **unbounded** common exterior with one wall locally the first sphere and the other having the same infinite surface jet there as the second sphere, their complete complex far fields cannot agree. In particular this excludes matching of an obstacle and its mirror at a single exposed transverse spherical patch, for every positive frequency and every incident plane parallel to the mirror.

Prove the local continuation around the intersection circle and the finite azimuthal spectrum assertion used in this conclusion. Also check the auxiliary analytic-germ assertion in sp5-local, which explains why the local PDE and the two zero sheets alone would not provide a contradiction without the physical conditions.
. Proof:
# theorem thm:mt-sphere

## statement
Let $K>0$, $d$ a unit vector and $p(X)=\exp(iK d\cdot X)$ the only incident wave with coefficient one. A legal sound-soft obstacle is a bounded nonempty path-connected open set $A\subset\mathbb R^3$ with complete compact smooth connected embedded one-sided boundary and connected own exterior $G_A=\mathbb R^3\setminus\bar A$. The true total $u_A=p+v_A$ solves $(\Delta+K^2)u_A=0$ on the whole exterior, with zero boundary and $v_A$ outgoing, with leading term $e^{iK|X|}F_A(\omega)/(4\pi|X|)$.

Let two distinct spheres of the same radius intersect transversely at a point $P$. Suppose the direction $d$ is not parallel to their line of centers. If $\partial A$ agrees locally at $P$ with the first sphere, no fixed real projection $\Re(\eta u_A)$, $|\eta|=1$, can have the jet of its local analytic continuation vanish on the second sphere at $P$ (that is, all Taylor coefficients of the restriction are zero). In particular the full complex jet cannot do so. No global containment, complete spherical collar, or aperture assumption is made.

Consequently, if two legal materials have an intersection point on the boundary of the **unbounded** common exterior with one wall locally the first sphere and the other having the same infinite surface jet there as the second sphere, their complete complex far fields cannot agree. In particular this excludes matching of an obstacle and its mirror at a single exposed transverse spherical patch, for every positive frequency and every incident plane parallel to the mirror.

Prove the local continuation around the intersection circle and the finite azimuthal spectrum assertion used in this conclusion. Also check the auxiliary analytic-germ assertion in sp5-local, which explains why the local PDE and the two zero sheets alone would not provide a contradiction without the physical conditions.

## proof
Chapter references are internal. In the first chapter only the local sphere formula with zero source on a short angular and radial patch is needed. Its k denotes the positive model frequency, with K there a Volterra kernel. Each later chapter uses K for the model frequency and has local formula labels. The local solutions in the last chapter are analytic-germ tests only.


# Chapter edge-ray-reflection

## 1. Logarithmic-radius continuation for Helmholtz

Use $r=|X-O|$, $t_{\log}=\log(r/R)$ and $\omega=(X-O)/r$. In this section write $s=t_{\log}$ on the exterior side. In $r\ge R$ set the genuine exterior field $u$ equal to zero in the material, and put
$$
 v(s,\omega)=(Re^s)^{1/2}u(O+Re^s\omega),\qquad s\ge0.
$$
The trace $v(0,\omega)$ is zero everywhere since the whole core ball is contained in the material closure. The field is locally Lipschitz, smooth off the physical wall, with distributional source on the latter. In $s>0$ its equation is
$$
 [\partial_s^2+\Lambda+p(s)]v=f,\qquad
 \Lambda=\Delta_{S^2}-\tfrac14,\quad p(s)=k^2 R^2 e^{2s},
$$
where $f$ is the wall source in these coordinates. This follows by direct substitution or from the three-dimensional radial Laplacian. In physical coordinates the source of the zero extension in the open region $r>R$ is the fluid-side normal derivative of the total times area measure, with the normal pointing into the fluid. This sign follows by integration by parts using the zero Dirichlet value.

For $\sigma>0$ on the inside use $\sigma=-t_{\log}$, $p_-(\sigma)=k^2R^2e^{-2\sigma}$. Define a real kernel on $0\le s\le\sigma$ by
$$
 K_{\sigma\sigma}-K_{ss}=(p(s)-p_-(\sigma))K,\qquad
 K(\sigma,0)=0,\qquad
 K(\sigma,\sigma)=\frac12\int_0^\sigma(p(v)-p_-(v))\,dv . \tag{R6}
$$
For existence extend $p(s)$ evenly to $s<0$, and prescribe the negative of the last boundary value at $s=-\sigma$. In variables $\xi=(\sigma+s)/2$, $\eta=(\sigma-s)/2$ the equation is $K_{\xi\eta}=a(\xi,\eta)K$ with continuous coefficient
$a=p(|\xi-\eta|)-p_-(\xi+\eta)$. Writing $d(\sigma)$ for the diagonal value, solve
$$
 K(\xi,\eta)=d(\xi)-d(\eta)+
       \int_0^\xi\int_0^\eta a(\alpha,\beta)K(\alpha,\beta)\,d\beta\,d\alpha .
$$
On each finite rectangle the iterates of the integral operator are bounded by $C^j(\xi\eta)^j/(j!)^2$. Thus the solution exists and is unique, antisymmetric under exchange and zero at $\xi=\eta$. It is smooth up to the sides of the original triangle on compact sets. For this last claim the integral gives bounded continuous first derivatives directly. On $\xi\ge\eta$ one can repeatedly differentiate the single integrals for $K_\xi,K_\eta$, splitting the latter at its interior diagonal when necessary. The coefficients and the solution on the other triangle are the reflected ones. At each order the integrands on the two closed triangles have the previous-order one-sided derivatives, the differentiated endpoint terms use at most that same order, and the resulting derivatives have continuous one-sided limits. This proves the stated regularity by induction.

For $Jv(\sigma)=\int_0^\sigma K(\sigma,s)v(s)\,ds$ take
$$
 w(\sigma,\omega)=-v(\sigma,\omega)-Jv(\sigma,\omega).
$$
It obeys
$$
  (\partial_\sigma^2+\Lambda+p_-)w=-f-J f . \tag{R7}
$$
In fact the commutator
$(\partial_\sigma^2+\Lambda+p_-)(I+J)-(I+J)(\partial_s^2+\Lambda+p)$
has diagonal coefficient $p_--p+2(K_\sigma+K_s)(\sigma,\sigma)$, integral kernel $K_{\sigma\sigma}-K_{ss}+(p_--p(s))K$ and endpoint terms $K(\sigma,0)v_s(0)-K_s(\sigma,0)v(0)$. Every term is zero by (R6) and the trace. This computation extends to distributions here by integrating against compactly supported smooth angular and radial tests. More explicitly, pairing first in the angles gives continuous functions of $s$ whose first derivatives have locally bounded variation from the equation and the wall measure. Their traces from the right exist at zero. Ordinary one-dimensional integration by parts for these functions gives the same formula, and angular differentiation commutes with the radial kernel. The finite surface measure in compact shells gives these variation bounds up to $s=0$ as well.

Define $\widetilde u=r^{-1/2}w$ inside $0<r<R$. Since $w(0)=0$ and $w_\sigma(0)=-v_s(0)$, the continuation and its first radial derivative match in the distributional trace at $r=R$. There is no spurious sphere source. In particular where the original surface coincides with a sphere patch and both sides of such a patch are clear of the remaining sources, this is an analytic continuation by the interior Helmholtz equation. For an interior point $Y$, $X=O+R^2(Y-O)/|Y-O|^2$ is its exterior inverse, and the first term is exactly
$$
              -\frac{R}{|Y-O|}\,u(X) . \tag{R8}
$$
The second term involves one integral over the intervening logarithmic radii. Equation (R7) shows the support rule: each exterior wall source $X$ contributes only its inverse point $X'$ and part of the radial segment from $X'$ to $O$. Indeed if its exterior logarithmic radius is $s$, the integral places it at $\sigma\ge s$ in the same direction. All statements here are on compact punctured regions away from $O$. No growth estimate or removability at $O$ is needed. In particular replacing (R8) alone by the full Helmholtz reflection is essential at nonzero frequency.


# Chapter sp5-circle

# A complete circle of two spherical zero sheets forces finite azimuthal spectrum

This argument uses local analytic data on the whole intersection circle. It allows other material outside either ball, with no global spherical envelope. The local obstruction and the additional effect of going around a complete circle are distinct. The companion **sp5-local.md** gives analytic local solutions when the circle is not required.

## 1. Statements and normalizations

Use coordinates \((x,\rho,y)\) about the \(x\)-axis, with \(\rho>0\) the transverse radius and \(y\) the azimuth of period \(2\pi\). Fix \(b>0,\ c_0>0\). Let
\[
  \Gamma=\{x=0,\ \rho=b\},\qquad
  \Sigma_\pm=\{x^2+\rho^2-b^2=\pm2c_0 x\},\qquad
  \alpha=\arctan(b/c_0)\in(0,\pi/2).
\]
Thus \(\Sigma_\pm\) are distinct mirror spheres. For any fixed \(K>0\), suppose a complex or real analytic solution \(U\) of \((\Delta+K^2)U=0\) exists in a neighborhood of **all** of \(\Gamma\), and vanishes on both spherical sheets there. Then \(U\) in a smaller circular tube is a finite Fourier polynomial in \(y\). A mirror-even solution with just one of these zero sheets automatically has the other. No parity is required if both sheets are given.

Consequently these local data on the whole circle are impossible for the actual exterior total of a unit incident plane with wave vector having nonzero transverse component, plus a true outgoing scattered wave, if the tube solution agrees with that total on any nonempty open subset of its connected exterior. The same impossibility holds for any fixed nontrivial real phase projection of such a total. In particular this includes a plane parallel to the mirror \(x=0\). Neither a complete sphere free of attachments nor any control on the obstacle outside the tube is assumed. The hypothesis about an entire circular tube is essential to the Fourier argument. If a genuine wall is spherical on an open neighborhood of this compact circle, local analytic continuation across each clear Dirichlet sphere patch supplies such a tube for the field itself, by spherical continuation or analytic boundary regularity; one still needs the second zero sheet or the mirror symmetry there.

Locally on an arc, decompose the solution into its even and odd parts under \(x\mapsto-x\). On a smaller mirror-invariant neighborhood each part still vanishes on both sheets. The following apply separately to each nonzero part. A rational angle \(\alpha/\pi=p/q\) in lowest terms is necessary. In the even case \(q\) must be even. The leading meridian degree \(n\) is congruent to \(q/2\) modulo \(q\) for an even part, and to zero modulo \(q\) for an odd part. The leading amplitude \(A(y)\) must solve
\[
 P_n(L,\mathcal D;\alpha) A=0,\qquad
     L=b^2 K^2,\qquad \mathcal D=\tfrac14+\partial_y^2.           \tag{Sph1}
\]
The polynomial below has exact degree \(d=\lfloor(q-3)/2\rfloor\) in its second variable for \(L\ne0\). Thus (Sph1) is a nontrivial constant-coefficient obstruction of order \(2d\), and \(q=3,4\) give absolute local exclusion. The whole-circle result follows by proving that among integer pairs \((n,j)\), \(n\ge1,\ j\in\mathbb Z\), only finitely many can satisfy
\[
                    P_n(L,\tfrac14-j^2;\alpha)=0 .               \tag{Sph2}
\]

## 2. The local recurrence

Put \(\zeta=x+i\rho\), \(w=(\zeta-ib)/(\zeta+ib)\), \(z=\bar w\), and regard \(w,z\) as independent variables in convergent power series. The inverse map is \(\zeta=i b(1+w)/(1-w)\). In particular
\[
 x=\frac{-2b\Im w}{|1-w|^2},\quad
 \rho=\frac{b(1-|w|^2)}{|1-w|^2},\quad
 x^2+\rho^2-b^2=\frac{4b^2\Re w}{|1-w|^2}.
\]
The mirror interchanges \(w,z\), and the two sheets give diameters of angles \(\mp\alpha\) modulo \(\pi\). The function \(V=\sqrt\rho\,U\) satisfies
\[
  \partial_w\partial_z V+
  \left[\frac{L}{(1-w)^2(1-z)^2}
                  +\frac{\mathcal D}{(1-wz)^2}\right] V=0 .     \tag{Sph3}
\]
Indeed conjugating the radial part by \(\sqrt\rho\) leaves \(\mathcal D/\rho^2\) in the meridian equation, and the conformal scale squared is \(4b^2/|1-w|^4\). The factor four in the complex Laplacian then gives (Sph3).

For one nonzero parity part take its first nonzero homogeneous meridian degree \(n\), with coefficients viewed as functions on an open \(y\)-interval. It is positive since the field vanishes on the circle. Its homogeneous polynomial is harmonic by (Sph3), hence is \(A(y)(w^n+z^n)/2\) in the even case or \(A(y)(w^n-z^n)/(2i)\) in the odd case. Evaluation at angle \(\alpha\) forces \(\cos(n\alpha)=0\) or \(\sin(n\alpha)=0\), respectively, proving the rationality and congruences. Here \(q\ge3\).

Use \(D\) temporarily for a scalar indeterminate in place of \(\mathcal D\). We compute the residual from one branch \(w^n H(w,z)\), with \(H=\sum h_{ij}w^i z^j\), \(h_{00}=1,\ h_{0j}=0\) for \(j>0\). Symmetrize by adding the interchanged branch and dividing by two in the even case, or subtracting it and dividing by \(2i\) in the odd case. For either part, all higher pure coefficients can thus be assigned by \(h_{r0}\), and all mixed terms are uniquely fixed by (Sph3). This follows directly by solving for the coefficient with both powers positive from terms two or more degrees earlier. For \(i,j\ge1\) the branch recursion is
\[
  (n+i)j h_{ij}
     =-L\!\!\sum_{a=0}^{i-1}\sum_{b'=0}^{j-1}
                (i-a)(j-b') h_{a b'}
       -D\!\sum_{\ell=1}^{\min(i,j)}\ell h_{i-\ell,j-\ell}.      \tag{Sph4}
\]
The shift of the pure power by \(n\) causes no omission: the right side has a factor \(w^n\) before integrating once in each variable.

Write \(S_\ell=\sin(\ell\alpha)/\sin\alpha\) for all integers \(\ell\), with \(S_0=0\). In degree \(n+r\) the normalized trace on the diameter of angle \(\alpha\) is
\[
                         \sum_{i+j=r} S_{i-j} h_{ij}.             \tag{Sph5}
\]
The removed factor is \(-\sin(n\alpha)\sin\alpha\) for the even branch and \(\cos(n\alpha)\sin\alpha\) for the odd branch. In degrees \(1\le r<q\), solve (Sph5) equal to zero by choosing \(h_{r0}\), since \(S_r\ne0\). In degree \(q\) this last pure term drops out, and we define
\[
                 P_n(L,D;\alpha)=\sum_{i+j=q} S_{i-j}h_{ij}.     \tag{Sph6}
\]
For a leading amplitude \(A(y)\) the same entries act as polynomials in \(\mathcal D\) on \(A\); before degree \(n+q\) there is no other free amplitude. Thus (Sph1) follows. All coefficients belong to \(\mathbb Q(\cos\alpha)\), since \(S_1=1\) and \(S_{r+1}=2\cos\alpha\, S_r-S_{r-1}\).

## 3. Exact highest derivative, including the lower boundary corrections

Every factor of \(L\) or \(D\) costs at least two in the shifted degree \(i+j\). Terms purely in \(D\) are radial multiples of \(w^n\) before symmetrizing and give zero trace in (Sph5); all intervening pure boundary corrections vanish for this radial equation. In even shifted degree \(2m\), terms of total parameter degree \(m\) likewise use only the constant part of the potential and are radial multiples. Therefore \(P_n\) is divisible by \(L\), with total degree at most \(m-1\) for \(q=2m\), at most \(m\) for \(q=2m+1\). We prove
\[
 \begin{array}{ll}
 q=2m:\quad [LD^{m-2}]P_n
       =(-1)^{m-1} S_2\,\dfrac{n\,n!\,m(n+m)}{(n+2m-1)!},\\[4pt]
 q=2m+1:\quad [LD^{m-1}]P_n
       =(-1)^m\,\dfrac{n\,n!}{(n+2m)!}.                          \tag{Sph7}
 \end{array}
\]
Both are nonzero. This proves the asserted exact degree also for every fixed small \(n\).

For that coefficient there is a single \(L\) insertion. In the even case the two extra spatial degrees beyond the minimum must come from \(3L(w^2+z^2)\); radial terms give zero and one extra degree cannot be supplied by a radial factor. In the odd case the single extra degree must come from \(2L(w+z)\). All remaining insertions are the constant term \(D\). This counting is unchanged by solving for a pure coefficient in (Sph5), since such a replacement preserves the degree. With just one \(L\) insertion the response splits into the forced mixed terms without pure boundary corrections and the homogeneous responses to those corrections, propagated using the constant potential \(D\).

Let \((a)_j=a(a+1)\cdots(a+j-1)\), \((a)_0=1\). For angular starting power \(k\) the constant-potential radial coefficients in \(u=wz\) are \((-D)^j/(j!(k+1)_j)\), by (Sph4). Compute the forced trace first. For \(q=2m\) use degrees \(2s,\ s\ge2\), divide out \(LD^{s-2}\), and consider the coefficients with \((i,j)=(s+1,s-1)\) and \((s-1,s+1)\). The two forced coefficients before taking their difference are
\[
 \frac{3(-1)^{s-1}\sum_{k=0}^{s-2}(n+k+1)(n+k+2)}
                   {(s-1)!(n+1)_{s+1}},\qquad
 \frac{3(-1)^{s-1}\sum_{k=0}^{s-2}(k+1)(k+2)}
                   {(s+1)!(n+1)_{s-1}} .
\]
Indeed \(k\) counts the constant \(D\) steps before the \(L\) step. In the first term the shift by \((3,1)\) skips \(n+k+1,n+k+2\) in the first denominator sequence; in the second the shift by \((1,3)\) skips \(k+1,k+2\) in the other sequence. The difference simplifies to
\[
               g_s=\frac{(-1)^{s-1}n(2n+s+2)}
                                      {(s-2)!(n+1)_{s+1}} .
\]
The normalized forced trace is \(S_2 g_s\). In the odd case use shifted degrees \(2s+1,\ s\ge1\), divide out \(LD^{s-1}\), and use shifts \((2,1)\) and \((1,2)\). The corresponding difference is
\[
  g_s=\frac{2(-1)^s\sum_{k=0}^{s-1}(n+k+1)}{s!(n+1)_{s+1}}
        -\frac{2(-1)^s\sum_{k=0}^{s-1}(k+1)}{(s+1)!(n+1)_s}
      =\frac{(-1)^s n}{(s-1)!(n+1)_{s+1}},
\]
now with angular factor \(S_1=1\).

To include the boundary feedback let \(\beta=0,1\) for the even and odd cases respectively, and set \(k_0=n+\beta\). At the indicated powers of \(L,D\) the transfer of a normalized pure trace inserted in shifted degree \(2s+\beta\) to degree \(2t+\beta\) is
\[
       T_{ts}=\frac{(-1)^{t-s}}{(t-s)!(k_0+2s+1)_{t-s}},
       \qquad t\ge s .
\]
This is the same radial recursion, now about the corrected pure power. Its unit lower triangular inverse is
\[
        (T^{-1})_{ts}=
             \frac{(k_0+t+s-1)!}{(t-s)!(k_0+2t-1)!}.
\]
For \(t>s\) the product entry in \(T^{-1}T\) reduces, up to a constant, to the alternating binomial sum in \(j=s,\ldots,t\) of \((k_0+t+j-1)!/(k_0+s+j)!\), a polynomial of degree \(t-s-1\), hence zero. Diagonal entries are one. The pure corrections cancel all traces before the final degree and have no free trace at the final degree. Applying \(T^{-1}\) therefore gives the surviving trace as the last component of \(T^{-1}g\), times the stated angular factor.

For the even case the resulting sum, after removing \(S_2 n\,n!/(n+2m-1)!\), is
\[
 \sum_{s=2}^m
 \frac{(-1)^{s-1}(2n+s+2)(n+s+2)_{m-2}}{(s-2)!(m-s)!}
                         =(-1)^{m-1}m(n+m).
\]
For example put \(j=s-2,\ M=m-2\); the polynomial is
\((n+j+4)_{M+1}+(n-M)(n+j+4)_M\).
Use \(\Delta(x)_a=a(x+1)_{a-1}\) for the forward difference. In the odd case, after removing \(n\,n!/(n+2m)!\), the sum is
\[
          \sum_{s=1}^m
           \frac{(-1)^s(n+s+2)_{m-1}}{(s-1)!(m-s)!}
                          =(-1)^m .
\]
This proves (Sph7), with the intermediate pure terms retained.

## 4. The joint high-order polynomial after exact removal of the radial term

Instead of sending only \(n\) or only the azimuthal order to infinity, put \(D=-\gamma n^2\). In this section \(L\ne0\) may be any fixed complex number, and \(\gamma\) may be complex. We prove
\[
 -\frac nL P_n(L,-\gamma n^2;\alpha)=
       J_q(\gamma;\alpha)+O_{q,\alpha,L}\big(n^{-1}(1+|\gamma|)^d\big),
                 \qquad d=\lfloor(q-3)/2\rfloor .                \tag{Sph8}
\]
In particular the bound also holds when \(|\gamma|\) is unbounded. Let \(U_*=WZ\) in two formal coordinates \(W,Z\), and let \(\ell=\ell(U_*)\) be the unique power series with
\[
             \ell=1+U_*\ell(\ell-1+\gamma).
\]
Define
\[
 \begin{split}
   A_{ab}(\gamma)&=[W^a Z^b]\,
       \frac{U_*\ell^2}{(1-W\ell)^2(1-Z\ell)^2},\\
   J_q(\gamma;\alpha)
       &=\sum_{\substack{a>b\ge1\\a+b=q}}
                  (1/b-1/a)\,S_{a-b}\,A_{ab}(\gamma).             \tag{Sph9}
 \end{split}
\]
The use of \(b\) as a summation index is local to these coefficient formulas.

For a proof use \(u=wz\) and remove the **exact** regular radial series \(F_n(u)\) for \(D/(1-u)^2\) from the branch:
\[
 w^n H=w^n F_n(u) B(w,z),\qquad
   uF_n''+(n+1)F_n'+\frac{D}{(1-u)^2}F_n=0,\quad F_n(0)=1 .
\]
All manipulations may be truncated at shifted degree \(q\). The normalized trace operation (Sph5) commutes with multiplication by a radial series, as multiplication by \(u^j\) preserves \(i-j\). Thus all preceding zeros and the first residual at degree \(q\) are unchanged by removal of \(F_n\). With \(r_n=uF_n'/(nF_n)\), \(E_w=w\partial_w,\ E_z=z\partial_z\), the equations become
\[
 \begin{split}
     r_n+r_n^2+\tfrac1n u r_n'&=\gamma u/(1-u)^2,\\
  \left( \tfrac1n E_wE_z+(1+r_n)E_z+r_n E_w\right) B
        &=-\tfrac Ln\,\frac{u}{(1-w)^2(1-z)^2} B .               \tag{Sph10}
 \end{split}
\]
Here \(r_n(0)=0\). For fixed \(\gamma\), through every fixed degree
\[
     r_n=r+O(n^{-1}),\qquad
     r=(g-1)/2,\qquad g=\sqrt{1+4\gamma u/(1-u)^2},
\]
taking the unit branch of the square root. This follows coefficientwise from the first equation, whose linear multiplier in power \(u^j\) is \(1+j/n\). For the second equation the multiplier on a mixed term \(w^i z^j\), \(j>0\), is \(j(1+i/n)\); all \(r_n\) terms act from strictly lower degree. Pure powers \(w^i\), \(1\le i<q\), are determined by the same boundary equations (Sph5). The free pure power at \(q\) is irrelevant and may be set to zero. Consequently, on this finite range, all coefficients are analytic in \(1/n\) near zero for every fixed \(\gamma\). At \(1/n=0\) they give \(B=1\) by the triangular equations. Write \(B=1+n^{-1} B_1+O(n^{-2})\). Then
\[
             ((1+r)E_z+r E_w)B_1
                         =-L\,\frac{u}{(1-w)^2(1-z)^2}.          \tag{Sph11}
\]
In particular no uncontrolled positive powers of \(n\) from derivatives of \(F_n\) remain.

Make the formal change \(w=W\ell(U_*),\ z=Z\ell(U_*)\). It is tangent to identity and radial. Its identity
\[
          1/\ell+U_*\ell=1+(1-\gamma)U_*
\]
gives \(u=U_*\ell^2\) and
\[
      \frac{(1+u)^2}{u}
                =\frac{(1+(1-\gamma)U_*)^2}{U_*},\qquad
      \frac{d\log u}{d\log U_*}=g(u).
\]
For the last equality differentiate the first one, using
\((1-u)^2/u+4\gamma=(1-(1-\gamma)U_*)^2/U_*\) and the unit branch at zero. Thus \(Z\partial_Z\log w=(g-1)/2\), \(Z\partial_Z\log z=(g+1)/2\). The transport operator on the left of (Sph11) is exactly \(Z\partial_Z\) in the new variables. The coefficients of \(B_1(W\ell,Z\ell)\) with \(Z\)-power \(b\ge1\) are therefore \(-L A_{ab}/b\). The holomorphic powers of \(W\) alone cannot contribute at degree \(q\) because \(S_q=0\). To see that the degree-\(q\) trace has been preserved, each normalized trace coefficient of degree \(r\) under the substitution is multiplied by \(\ell^r\) at that degree and above. Lower positive degrees already have zero normalized trace, and \(\ell(0)=1\). This also explains why the pure corrections for the lower boundary equations have not been discarded. Pairing \(a,b\) and \(b,a\) in the degree-\(q\) trace now gives (Sph9) and (Sph8) for each fixed \(\gamma\).

For a precise polynomial and uniform bound, expand
\[
      A_{ab}=\sum_{j=0}^{\min(a,b)-1}
         (a-j)(b-j) [U_*^j]\ell^{a+b-2j}.                        \tag{Sph12}
\]
The coefficients \([U_*^j]\ell\) are polynomials in \(\gamma\) of degree \(j\) with nonnegative coefficients and leading coefficient one. This follows by induction from \(\ell-1=U_*(1+(\ell-1))(\gamma+(\ell-1))\). Consequently \(J_q\) has degree at most \(d\). Its degree-\(d\) coefficient is \(m S_2\) for \(q=2m\), and one for \(q=2m+1\). Indeed only \(a=m+1,b=m-1\) or \(a=m+1,b=m\), respectively, contributes to that degree, with \(j=b-1\); the leading coefficient of \([U_*^j]\ell^h\) is \(\binom{h+j-1}{j}\). This agrees with (Sph7). Both sides of (Sph8) before taking the difference are polynomials of degree at most \(d\) in \(\gamma\). Evaluate the fixed-\(\gamma\) estimate at \(d+1\) distinct fixed points and invert the resulting fixed Vandermonde matrix. The error coefficients are \(O(1/n)\) individually, proving the uniform form of (Sph8).

One useful corollary, without any change of angle, is that **all complex roots** \(D\) of \(P_n(L,D;\alpha)\) satisfy
\[
                                |D|\le C n^2.                     \tag{Sph13}
\]
For large \(n\) the polynomials on the left of (Sph8) have uniformly bounded coefficients and nonvanishing leading coefficients bounded below, so the roots in \(\gamma\) stay bounded (compare the top power with the sum of the others outside a large disk). The finitely many small \(n\) follow from (Sph7). If \(d=0\) there are no roots. Equivalently the characteristic exponents of (Sph1) are \(O(n)\).

## 5. Positivity at a conjugate angle and finiteness of the integral pairs

Let \(\alpha_*=\pi/q\). At this angle \(S_{a-b}>0\) for all indices in (Sph9), since \(0<a-b<q\). From (Sph12) every \(A_{ab}\) is positive for \(\gamma\ge0\), with nonnegative polynomial coefficients. The polynomial \(J_q(\gamma;\alpha_*)\) has strictly positive constant and leading coefficients. Hence
\[
         J_q(\gamma;\alpha_*)\ge c_q(1+\gamma)^d
                          \qquad(\gamma\ge0),                    \tag{Sph14}
\]
for some \(c_q>0\), and a lower bound by a positive constant persists for \(-\delta_q\le\gamma\le0\). At general angles, \(J_q(0;\alpha)=(-1)^{p+1}q\cot\alpha/(2\sin\alpha)\). Indeed at \(\gamma=0\) one has \(\ell=1\) and \(A_{ab}=ab\). The full unpaired sum is \(\sum_{a=1}^{q-1} a S_{2a-q}\); use \(\sum_{a=1}^{q-1} a e^{2ia\alpha}=-q/(1-e^{2i\alpha})\). The positivity for all \(\gamma\ge0\) is needed only at \(\alpha_*\).

We transfer **exact zeros**, with the frequency parameter allowed to change under a field embedding. If \(p\) is even then \(q\) is odd. Replacing \(\alpha\) by \(\pi-\alpha\) multiplies \(S_\ell\) by \((-1)^{\ell+1}\). Each shifted-degree-\(r\) equation (Sph5) receives the common factor \((-1)^{r+1}\), leaving the solved coefficients unchanged, and the final factor at the odd \(q\) is one. This changes \(p\) to the odd numerator \(q-p\), possibly giving an angle greater than \(\pi/2\), harmless here for the algebraic recurrence. We may thus suppose the numerator used in the recurrence is odd, coprime to \(2q\).

The cyclotomic automorphism on the \(2q\)-th roots of unity which takes \(e^{ip\pi/q}\) to \(e^{i\pi/q}\) sends \(\cos\alpha\) to \(\cos\alpha_*\). It therefore sends every \(S_\ell\) to its corresponding value at \(\alpha_*\). Restrict it to the coefficient field and extend it to the field generated also by \(L\) as an embedding into \(\mathbb C\). If \(L\) is algebraic, choose any root of its transported minimal polynomial over the coefficient field. If \(L\) is transcendental, its image may be \(L\) itself, transcendental also over the new number field. In either case the image \(L'\) is one fixed nonzero complex number for all orders. The rational numbers \(1/4-j^2\) are fixed. Thus any solution of (Sph2) gives
\[
                      P_n(L',1/4-j^2;\alpha_*)=0.                \tag{Sph15}
\]
This transfer needs no positivity or reality of \(L'\).

For \(|j|\ge1\), take \(\gamma=(j^2-1/4)/n^2\ge0\) in (Sph8) at the transported parameters. For large enough \(n\), uniformly in \(j\), the error bound is smaller than half the right-hand lower bound in (Sph14). For \(j=0\) use \(\gamma=-1/(4n^2)\) and the bound near zero. Thus (Sph15) is impossible for all sufficiently large \(n\). For the finitely many remaining \(n\), (Sph7) excludes an identically zero polynomial in \(D\), so there are only finitely many possible integers \(j\). This proves the finiteness assertion for (Sph2). The embedding argument is qualitative and does not transfer a numerical lower bound at \(\alpha_*\) to a small nonzero value at the original angle.

## 6. A complete circle and the actual plane wave

A full neighborhood of the compact circle contains a product of a meridian disk about \(w=0\) with the whole angular circle. Decompose into the two mirror parities there. Fourier projection in \(y\) of either parity gives an analytic meridian germ; for instance integrate the Taylor coefficients on a smaller disk of uniform convergence obtained by compactness and local analyticity. The equation and the two sheet traces commute with the projection, and (Sph3) now has \(D=1/4-j^2\). Each nonzero Fourier coefficient has some finite first meridian degree \(n\), and §§2–3 give (Sph2). Thus §5 permits only finitely many azimuthal Fourier indices. If a Fourier coefficient is a zero germ it vanishes throughout the connected smaller disk by analyticity, so one common finite set of indices suffices on that tube. Irrational angles and the excluded low denominators were already settled by §2 and (Sph7). Multiplication back by \(1/\sqrt\rho\) does not change any azimuthal index.

For the physical consequence write \(\mathcal R=\partial_y\) for the infinitesimal rotation about the \(x\)-axis. It is a globally defined first-order differential operator with affine coefficients also in Cartesian coordinates. If all retained indices lie in \([-J,J]\), then
\[
                   \prod_{j=-J}^{J}(\mathcal R-ij)\,U=0            \tag{Sph16}
\]
on the tube. For real fields the product is real. On the open part agreeing with the actual exterior solution, or with its fixed real phase projection, (Sph16) therefore holds for that solution. Its left side is analytic throughout the connected physical exterior, so it vanishes there. This step uses no global rotational symmetry of the body and does not need the full rotations of any near-wall exterior point to stay in the exterior.

At sufficiently large positive \(x\), take a circle of fixed transverse radius \(\rho_*>0\) about the axis. The entire circle lies in the physical exterior since the body is bounded. By (Sph16) and Fourier integration on this circle the angular function belongs to the fixed finite-dimensional space of modes \([-J,J]\). For the complex total multiply by the constant phase \(e^{-iK d_x x}\) on that circle. The outgoing part tends to zero uniformly by the \(O(1/|X|)\) expansion. The limit, up to a nonzero constant phase due to the coordinate origin, is
\[
                     e^{i K \rho_* |d_\perp|\cos(y-y_0)} .
\]
For a real phase projection, take a sequence \(x\to+\infty\) on which the longitudinal incident phase is constant modulo \(2\pi\), using any sequence if \(d_x=0\). The corresponding limit is a nonzero constant multiple of \(\cos(\beta+K\rho_* |d_\perp|\cos(y-y_0))\) for some fixed real phase \(\beta\). Since \(K\rho_*|d_\perp|>0\), neither limit is a finite Fourier polynomial: writing \(Z=e^{i(y-y_0)}\), analytic continuation would identify it with a Laurent polynomial on \(\mathbb C^\times\), whereas along \(Z=-it,\ t\to+\infty\), the growing exponential has size \(\exp(K\rho_*|d_\perp|(t-1/t)/2)\) and cannot be canceled by a decaying exponential in the real-projection formula. A fixed finite-dimensional space of continuous functions is closed under uniform convergence. This is the desired contradiction.

The argument proves exclusion for an actual complete analytic circular germ, even with material elsewhere outside both spheres. It does not assume that local agreement on a shorter arc automatically yields a single-valued continuation around an entire circle.


# Chapter sphere-arc

# From one analytic germ to an entire turn on the universal cover

Continue with (Sph1)–(Sph7) of sp5-circle. The following continuation argument is needed because a physical body given on a small spherical patch is not assumed to have any rotational collar. The argument on the universal cover alone does not give periodicity.

**Continuation claim.** Suppose $V$ is an analytic solution of (Sph3) near $(w,z,y)=(0,0,y_0)$, vanishing on the two indicated diameters, with $K>0$. Here $z=\bar w$ on the real slice, and independent complex variables are used for germs. For every finite $T$ there is $r_T>0$ for which this germ continues as a single analytic function in
$$
            |w|,|z|<r_T,\qquad |y-y_0|<T.
$$
It continues to satisfy the equation and both diameter conditions. The claim does not require a full circle of physical data.

It suffices to treat one parity at a time. Unless the germ vanishes identically we have $\alpha/\pi=p/q$ as in the circle proof. Use $w=r e^{i\phi}$, $z=r e^{-i\phi}$ in each homogeneous polynomial. Thus the angular coefficients at degree $l$ have frequencies $-l,-l+2,\ldots,l$. Put $E=r\partial_r$, $D=\tfrac14+\partial_y^2$, $L=b^2K^2$, and
$$
  V_0(r)=\frac{4D r^2}{(1-r^2)^2},\qquad
  W(r,\phi)=\frac{4L r^2}{(1-r e^{i\phi})^2(1-r e^{-i\phi})^2}.
$$
The equation is $(E^2+\partial_\phi^2+V_0+W)V=0$. We first use only formal series and scalar $D$. Each entry of every triangular matrix below involves finitely many coefficients and is polynomial in $D$.

## 1. Radial conjugation and bounds for large tangential derivatives

Let $C$ send $r^j$ to the regular series
$$
 R_j=r^j\sum_{a\ge0}c_{j,a}r^{2a},\qquad c_{j,0}=1,\qquad
        (E^2+V_0)R_j=j^2R_j .
$$
It is unit lower triangular in the ascending power basis, with
$$
          a(j+a)c_{j,a}=-D\sum_{h=1}^a h\,c_{j,a-h}.
$$
Write $B=C^{-1}rC$ for multiplication by $r$ in this basis, $A=C^{-1}EC$, $N=\operatorname{diag}(0,1,\ldots)$. We have
$$
          A^2+V_0(B)=N^2,\qquad [N^2,B]=2BA+B.                 \tag{R1}
$$
The latter is the conjugate of the commutator of $E^2+V_0$ with $r$. In particular $A_{jj}=j$, $B_{j+1,j}=1$, and $B$ is strictly lower triangular.

For any fixed $H>0$ and $l\ge1$, uniformly for scalar $|D|\le H l^2$,
$$
 \begin{split}
     |C_{lj}|+|(C^{-1})_{lj}|&\le C_H^l,\quad 0\le j\le l,\\
     \|[C^{-1}W C]_{lj}\|_{\phi,1}
                     &\le C_H^{l-j},\qquad j\le l-2 .           \tag{R2}
 \end{split}
$$
Here the angular norm is the sum of the absolute Fourier coefficients, and constants may also depend on the fixed problem. The second bound is zero in the sense that the entries vanish for $j=l-1,l$. Angular degree in that bound is $\le l-j-2$, and parity of the frequencies is that of $l-j$.

For the first bound, the corresponding recurrence for $R_{-l}$ with leading $r^{-l}$ is used only up to $a\le l/2$, far short of its singular step. For $l>0$ use the dual identity
$$
                  (C^{-1})_{lj}=[r^{-j}]R_{-l}.                  \tag{R3}
$$
Indeed $[r^0]R_j R_{-l}=0$ for $0\le j<l$, since applying $E$ to $(ER_j)R_{-l}-R_j ER_{-l}$ gives $(j^2-l^2)R_j R_{-l}$ through degree zero, and the Euler derivative has zero constant term. The pairing is one for $j=l$ and zero for $j>l$. This proves (R3) and does not require a negative degree solution through its later singular step.

For the positive recurrence the divisors are at least $a^2$ in modulus. For the truncated negative one $a(l-a)\ge a^2$ as well. A contribution from $p$ steps with positive increments $h_1+\cdots+h_p=a$ is bounded by
$$
       \frac{(H l^2)^p}{(p!)^2}\,\prod_i h_i
                     \ \le\ e^{2\sqrt H\, l}\, 2^a .
$$
There are at most $2^a$ compositions. The same bounds apply throughout the finite matrix of indices $\le l$ with this same $D$ range, even when the row is smaller than $l$. Consequently $C^{-1}WC$ is bounded by $C_H^l$ by raw multiplication, since $W$ has at most polynomial growth of coefficient norms. For $j<l/2$ this suffices after squaring the constant. The order, angular degree and parity follow directly from the series for $W$ and the radial increments of even size.

The near-diagonal estimate requires more. Restrict the lower triangular identities (R1) to the block $\lceil l/2\rceil\le i,j\le l$. Let $a_h$ majorize the absolute entries of $A/l$ at positive distance $h$ from its diagonal, and $b_h$ the absolute entries of $B$ there. The needed recursions, writing $a(X)=\sum_{h\ge1}a_h X^h$, $b(X)=\sum_{h\ge1}b_h X^h$, are majorized by
$$
          a=a^2+4H\,\frac{b^2}{(1-b^2)^2},
              \qquad b=X+4 b a .                              \tag{R4}
$$
In the first identity take $(i,j)$ with $i>j$; the diagonal terms give $(i+j)A_{ij}$ with $i+j\ge l$. In the second, for $i>j+1$, the diagonal right term gives
$$
    (i^2-(j+1)^2)B_{ij}=2\sum_{s=j+1}^{i-1} B_{is} A_{sj},
$$
with divisor at least $l$ in this block. This justifies (R4) by induction on $h$. The majorant functions with constant term zero are convergent near zero by the finite analytic implicit function theorem and have nonnegative coefficients by recursion. The substitution $C^{-1}W C=W(B,\phi)$ is legitimate on lower triangular blocks. Its absolute angular coefficients are majorized by the coefficients of $4L b^2/(1-b)^4$. This yields the remaining bound in (R2).

## 2. The triangular system and the cost of a resonance

Write
$$
               V=C Y,\qquad Y=\sum_{l\ge0}r^l Y_l(\phi,y).
$$
The matrices are applied formally with $D=\mathcal D$; this substitution is exact since all these operators have constant coefficients in $y$. Each $Y_l$ is an angular trigonometric polynomial of the same parity in $\phi$ as the chosen reflection part, with frequencies in the same degree range as before. Its value at $\phi=\alpha$ is zero because the radial transform commutes with that evaluation. We have $Y_0=0$. Put $W_{lj}=[C^{-1}W C]_{lj}$. Then
$$
   (l^2+\partial_\phi^2)Y_l
              =-\sum_{j\le l-2} W_{lj}(\mathcal D,\phi) Y_j.    \tag{R5}
$$
The right side contains only frequencies of magnitude $\le l-2$. Write $G_l$ for its angular inverse using only these frequencies. For $l\ge2$ the divisor is at least $4(l-1)$. In the fixed reflection part the only remaining term of $Y_l$ is $a_l(y)h_l(\phi)$ where $h_l=\cos(l\phi)$ or $\sin(l\phi)$. For a nonresonant $l$, set
$$
                  a_l=-G_l(\alpha,\cdot)/h_l(\alpha).
$$
The nonzero denominators are bounded away from zero by rationality. For a resonant $l$ one needs $G_l(\alpha,\cdot)=0$ and the coefficient $a_l$ is not determined at that step.

Start at a resonant $n\ge1$. With all $Y_j$ for $j<n$ held as inputs, $Y_n=G_n+a_n h_n$. Solve at $n+1,\ldots,n+q-1$ by the nonresonant rule and form the compatibility at $n+q$. It reads
$$
           \sigma_n P_n(L,\mathcal D;\alpha)a_n
                     +\sum_{j<n} T_{nj}(\mathcal D)Y_j=0,        \tag{R6}
$$
where $\sigma_n=-\sin(n\alpha)\sin\alpha$ in the even case or $\cos(n\alpha)\sin\alpha$ in the odd case. To see the coefficient exactly, set all preceding inputs zero. In the original series the term $r^n a_n h_n$ starts the branch, and each subsequent nonresonant pure harmonic is fixed by the trace, giving precisely (Sph4)–(Sph6). Applying $C$ back adds only terms of zero trace from earlier orders and cannot change the first nonzero compatibility residual. The choice of the pure harmonic at the final degree is immaterial. This argument retains every intermediate order.

For any fixed $H>0$, scalar $|D|\le H(n+q)^2$, the operator from the angular $\ell^1$ coefficient vector to a scalar obeys
$$
                    \|T_{nj}(D)\|\le M^{n-j}/n\qquad(j<n) .    \tag{R7}
$$
Indeed (R2) for intermediate rows $l\in[n,n+q]$ holds with $H$ replaced by $H(1+q)^2$. Multiplication by a trigonometric polynomial costs at most its coefficient norm. Every summand has at least the inverse in the final equation, costing $O(1/n)$. The number of intermediate paths is bounded in terms of $q$, and products of the exponential constants cost at most $C^{n+q-j}$, which can be absorbed as $n-j\ge1$. This is why solving the resonance will not cost an uncompensated power of $n$.

## 3. A uniform norm on the sequence of all tangential jets

For $d=\lfloor(q-3)/2\rfloor$, (Sph7) and (Sph8) give constants $c,C>0$ such that for all the resonant $n\ge1$, writing
$$
    \sigma_nP_n(L,\tfrac14+\partial_y^2;\alpha)
                           =\sum_{a=0}^d p_{n,a}\partial_y^{2a},
$$
we have
$$
     |p_{n,a}|\le C n^{-1-2a},\qquad |p_{n,d}|\ge c n^{-1-2d}.
                                                               \tag{R8}
$$
For the upper bounds take scalar $D$ in a fixed disk of radius proportional to $n^2$ and extract polynomial coefficients by Cauchy, then shift by $1/4$. The explicit leading coefficient is unaffected by the shift, and the finitely many small indices have nonzero leading coefficient by (Sph7).

Fix $B_*>1$ large. For germs in $y$ of index $l\ge1$ use
$$
             \|f\|_l=\sup_{p\ge0}
       \frac{\|\partial_y^p f(y_0)\|}{(B_* l)^p},
$$
using absolute value or the angular coefficient sum. Allow the value infinity until an estimate has been established. The following elementary bound will be used with $j\le l$. If a scalar or angular operator polynomial $T(D)$ has norm at most $M$ for $|D|\le 2(1+B_*^2) l^2$, then
$$
              \|T(\mathcal D)f\|_l\le2M\|f\|_j .
$$
Indeed its $D^a$ coefficient costs at most $M[2(1+B_*^2) l^2]^{-a}$ and each $\mathcal D^a$ costs at most $(1/4+B_*^2 j^2)^a$ in the index-$j$ norm. This estimate also works with the scalar input norm and target both indexed by $j$, using the same disk when $l\ge j$. The recurrence (R7) allows exactly the disks needed after choosing $H$ once, depending only on $B_*$.

The initial derivatives of $a_n$ up to order $2d-1$, when present, have size $\le C_1^n$ at $y_0$. To check it for the transformed coefficients $Y_n$, the original analytic coefficients $V_j$ in $r$ have derivatives of order $h$ bounded in the angular coefficient sum by $C^{j+h+1}h!$ by Cauchy on a fixed small polydisk. Each inverse matrix entry on row $n$ has degree $\le(n-j)/2$ in $D$. By (R2) and Cauchy its coefficient of degree $a$ is bounded by $C_2^n n^{-2a}$. For $2a\le n$ and $p<2d$, $(2a+p)!\, n^{-2a}\le C_d^n$. The binomial expansion of $\mathcal D$ and the sum over the row preserve an exponential bound. In fact the highest angular frequency of $Y_n$ is already unchanged by the lower radial entries.

Apply $\partial_y^p$ to (R6), divide by $|p_{n,d}|(B_* n)^{p+2d}$ and use (R8). The total coefficients multiplying earlier normalized derivatives of $a_n$ are at most
$$
                   (C/c)\sum_{a<d} B_*^{-2(d-a)}<1/2
$$
by our fixed choice of $B_*$. For $d=0$ the sum is empty. The inverse multiplier on the forcing costs at most $C' n$ in the corresponding normalized units. By (R7) that cost is canceled. Induction in $p$ (not an a priori finiteness assumption on the supremum) yields
$$
       \|a_n\|_n\le C_3^n+\sum_{1\le j<n} C_3^{n-j}\|Y_j\|_j.
$$
In using (R7) at degree $n$ the input norm has index $j<n$; the larger polynomial disk for $n+q$ is more than sufficient. Every statement has been obtained from finite differentiations of a germ.

Combining with the angular inverse and the nonresonant trace rule of (R5) gives, on increasing a fixed constant,
$$
           \|Y_l\|_l\le C_4^l+
                       \sum_{1\le j<l} C_4^{l-j}\|Y_j\|_j .
$$
Beginning with zero constant term this proves $\|Y_l\|_l\le C_5^l$, for instance by division by $C_4^l$ and an elementary geometric sum. Going back by $C$ and the first part of (R2) gives
$$
                 \|\partial_y^p V_l(y_0)\|_{\phi,1}
                           \le C_6^l (B_* l)^p                 \tag{R9}
$$
for every $p\ge0$, again by polynomial coefficient bounds. Each $V_l$ consequently has an entire extension with coefficient sum bounded by $(C_6 e^{B_* T})^l$ on $|y-y_0|\le T$. The angular coefficients of $r^l V_l$ are exactly the coefficients of monomials $w^a z^{l-a}$. The full series converges normally on a polydisk of radius, for example, $(2C_6 e^{B_*T})^{-1}$ in $w,z$. It agrees with the given germ. All the identities continue by analyticity. This proves the continuation claim.

## 4. Sliding along the true spherical wall

Assume one solution is the actual total field in the connected exterior of a smooth one-sided material, or any fixed nontrivial real projection of it. Suppose near one point of the intersection circle the material wall agrees with one of the spheres, and the field has an analytic continuation there, zero on that sphere and the second sphere. The field is not identically zero: in the exterior a unit plane plus a decaying correction cannot vanish, and a real projection cannot vanish either by varying the incident phase along a ray.

Use the claim with $T>2\pi+1$. On this lifted circular tube the continued field is analytic and vanishes on both spheres. Multiplication back by $1/\sqrt\rho$ is regular throughout a sufficiently small tube. Starting from the given arc, propagate the property that the true wall is locally the first sphere and that the continuation equals the actual field on the fluid side. We justify the closed step. At a limit along this lifted arc, the circle point lies on the actual wall by closedness. The normals and all wall jets agree by continuity in fixed graph coordinates. Take a ball in a single sheet of the continued tube with a small graph box at that point. In its connected fluid side the continued field and the actual field agree by analytic continuation from earlier points in the same box. Thus the analytic function is zero on the actual graph. Write it in analytic surface coordinates of the sphere as $a H(a,Y)$ with $a$ a signed normal distance and $H$ analytic. The actual smooth graph is $a=f(Y)$ with all jets zero at the origin of the chart. If $f$ is nonzero arbitrarily close to that origin, $H(f(Y),Y)$ vanishes on open sets accumulating there. Its derivatives of every fixed order are zero at the limit by continuity. Their jets are those of $H(0,Y)$ by flatness of $f$. Thus $H(0,Y)$ vanishes identically near the point, giving both zero Cauchy data on the sphere. The analytic solution would be zero, impossible. Hence $f=0$ locally. This proves the closed step, including possible pressure zeros. The property is open by definition, so it persists through an entire turn and a little beyond.

On overlap after a full turn the two germs agree on the actual fluid side with the same physical solution, so they agree by analyticity. This proves periodicity near the circle and gives a single-valued analytic solution in a whole circular tube. No extension across an independently chosen second solid or through a bounded common-fluid component is being imposed. The complete-circle theorem of sp5-circle now applies.


# Chapter sphere-close

# Physical implications at a single crossing point

Take Euclidean coordinates with origin the midpoint of the centers and $x$ along their line. The incident field acquires only a fixed nonzero phase from this choice of origin; this coordinate convention changes no experiment. The notation of sp5-circle applies with $b$ the radius of the intersection circle and $2c_0$ the center separation.

The local analytic continuation of the physical total across a smooth zero sphere patch follows from the actual Dirichlet condition. For clarity, in spherical coordinates about that sphere use the logarithmic radius and the transform of edge-ray-reflection §1 on a short angular patch and sufficiently short interval. There is a source-free collar on the actual fluid side by the one-sided boundary condition. The formula there is local in angle. It applies outward-to-inward as written, or with the two radial potentials interchanged and the log coordinate reversed if the local fluid is inside the sphere. The same kernel proof works with these two smooth potentials. The extended value and first radial derivative match, so the extension is a distributional homogeneous solution on both sides and therefore real analytic by interior ellipticity, also seen by the harmonic lift. All of this applies to a real projection as well.

If its restriction has zero jet on the other sphere, analyticity gives zero there on an open patch. Apply sphere-arc to the resulting germ, with its first actual wall, to get a single-valued analytic whole circular tube. The finite spectrum and physical exclusion in sp5-circle yield a contradiction. In particular the absolute real projection used here cannot be identically zero in the open fluid, as follows from the incident plane and decay.

For two legal materials with equal far fields, Rellich and continuation give equality of their true totals in the unbounded common exterior. Approach the indicated exposed intersection through that open set. For every fixed multiindex all the derivatives agree there; smooth up-to-boundary regularity in the two own exteriors gives equal jets at the point. The zero trace on the second wall and the equality of surface jets imply that the analytic continuation of the first solution has Taylor restriction zero on the second sphere. Indeed graph parametrizations in its tangent plane have identical Taylor polynomials through every fixed order, so the chain rule gives the same coefficients. This contradicts the first part. The argument never continues one physical solution into a hidden component by asserting it agrees with the other. In the mirror case the centers are reflected into one another, their joining line is normal to the mirror, and transversality precludes coincidence. The nonparallel direction condition holds automatically.


# Chapter sp5-local

# Why a spherical arc alone admits local analytic solutions

Use the notation and the proven formulas of **sp5-circle.md**. This is a test on analytic Helmholtz germs. It neither specifies an incoming wave nor gives an exterior scattering counterexample. The two spherical sheets are subsets of the zero set; there can be other local zeros.

## 1. Local and periodic existence criteria

Fix \(K,b,c_0>0\) giving \(\alpha/\pi=p/q\) in lowest terms. For a chosen parity let the resonant degrees be the positive integers \(k\) with \(\cos(k\alpha)=0\) in the even case, \(\sin(k\alpha)=0\) in the odd case. The even case requires \(q\) even. For the odd case the resonant degrees are multiples of \(q\). When available the sequence is a single arithmetic progression of step \(q\).

For either available parity, a nonzero local analytic Helmholtz germ with that parity vanishing on both spherical sheets exists on a short arc for **every** \(q\ge5\). In the mirror-even case this means every even \(q\ge6\). For a solution on a complete periodic circular tube there is an exact additional criterion: at least one resonant degree \(k\) and one integer \(j\) must satisfy
\[
                        P_k(L,1/4-j^2;\alpha)=0.                 \tag{G1}
\]
The necessity for a periodic solution follows from §6 of **sp5-circle.md**. We prove sufficiency and the local assertion with one construction.

In the local case choose a resonant \(k\) and any complex root \(D\) of \(P_k(L,D;\alpha)\), available since (Sph7) gives positive degree when \(q\ge5\). In the periodic case use the \(D=1/4-j^2\) in (G1). For this fixed \(D\) the resonant roots in \(k\) are finite. Indeed (Sph8) with \(\gamma=-D/k^2\) gives
\[
     P_k(L,D;\alpha)=-L J_q(0;\alpha)/k+O(k^{-2}),\qquad
     J_q(0;\alpha)=(-1)^{p+1}q\cot\alpha/(2\sin\alpha)\ne0 .      \tag{G2}
\]
Take \(N\) the **largest** resonant root for this \(D\). There is a constant \(\delta>0\) with \(|P_k|\ge\delta/k\) at all later resonant degrees, by (G2) and the finitely many remaining nonzero values. Choose \(\kappa\) with \(1/4+\kappa^2=D\). The factor \(e^{\kappa y}\) is analytic on the unwrapped arc; choose \(\kappa=ij\) in the periodic case.

## 2. A convergent resonance construction

For each \(k\ge N\) let \(G_k(w,z)=w^k\sum_{i,j\ge0}c^{(k)}_{ij}w^i z^j\), with \(c^{(k)}_{00}=1\), all other pure coefficients zero, and the mixed coefficients given by (Sph4) with \(n=k\). For a fixed \(B>1\) sufficiently large, uniformly in \(k\),
\[
      \sum_{i+j=r}|c^{(k)}_{ij}|\le B^r/(k+r)\qquad(r\ge1).       \tag{G3}
\]
In fact this sum vanishes at \(r=1\). For \(r\ge2\) the denominator \((k+i)j\) is at least \(k+r-1\) when \(i,j\ge1\). The sum of the absolute potential coefficients of total degree \(h-2\) is bounded by \(v_h=C_{L,D}(h+1)^3\) for \(h\ge2\). By induction the numerator sum is bounded by \(\sum_{h=2}^r v_h B^{r-h}\), using the weaker bound \(B^s\) also at \(s=0\). Choose \(B\) with \(2\sum_{h\ge2}v_h B^{-h}\le1\). This proves (G3), hence convergence on a common small bidisk.

Write \(\mathcal S G_k=(G_k(w,z)+G_k(z,w))/2\) or \((G_k(w,z)-G_k(z,w))/(2i)\) according to parity. Let \(\beta_{k,r}\) be the coefficient of radial power \(k+r\) on the diameter of angle \(\alpha\) in \(\mathcal S G_k\). Thus \(\beta_{k,0}\) is \(\cos(k\alpha)\) or \(\sin(k\alpha)\); every nonzero such value has magnitude bounded below by a fixed positive constant by rationality of the angle. Also \(|\beta_{k,r}|\le B^r/(k+r)\) for \(r\ge1\). Seek the meridian germ \(\sum_{k\ge N} a_k\mathcal S G_k\); its trace equations are
\[
                   \sum_{k=N}^l a_k\beta_{k,l-k}=0
                                      \qquad(l\ge N).            \tag{G4}
\]
At the first resonance set \(a_N=1\). At every block beginning at \(r=N+tq,\ t\ge0\), the equation of degree \(r\) is already satisfied by the preceding block (and trivially for \(r=N\)). Solve the following \(q-1\) nonresonant equations by substitution in terms of \(a_r\):
\[
  a_{r+h}=u_h a_r+v_h',\qquad |u_h|\le C/r,\quad
  |v_h'|\le C\Theta_r/r,\qquad
  \Theta_r=\sum_{k=N}^{r-1}|a_k| B^{r-k},\qquad 1\le h<q .
\]
Indeed the earlier-block source at step \(h\) is bounded by \(B^h\Theta_r/(r+h)\). The contributions of the current block that precede its diagonal term have coefficients at most \(B^q/r\). Divide by the fixed positive lower bound of the diagonal and induct over the bounded number \(q-1\) of steps.

At the next resonance the pure coefficient \(a_{r+q}\) has multiplier zero. The resulting equation is
\[
       M_r a_r+E_r=0,\quad |E_r|\le C\Theta_r/r,\quad
       M_r=\beta_{r,q}+\sum_{h=1}^{q-1}u_h\beta_{r+h,q-h}.
\]
Here \(M_r\) is exactly the trace response from the single incoming pure coefficient at degree \(r\) with the intervening nonresonant equations solved. By (Sph4)–(Sph6) it is \(P_r\) times the removed factor of magnitude \(\sin\alpha\). For the first block both terms are zero. Thereafter \(|M_r|\ge\delta\sin\alpha/r\), so the equation uniquely determines \(a_r\) with \(|a_r|\le C\Theta_r\). All \(a_{r+h}\), \(0\le h<q\), enjoy the same bound for these later blocks. Consequently
\[
     \Theta_{r+q}=B^q\Theta_r+\sum_{h=0}^{q-1}|a_{r+h}|B^{q-h}
                     \le C'\Theta_r\qquad(r>N).
\]
The first block is fixed and finite. These estimates prove at most exponential growth for all \(a_k\).

By (G3) the series converges normally on a sufficiently small bidisk, with derivatives converging on smaller ones. It solves (Sph3) with scalar \(D\) and both zero traces by (G4) and parity. The leading coefficient is nonzero. Multiply by \(e^{\kappa y}/\sqrt\rho\) and set \(z=\bar w\) for the actual meridian variables. This is an analytic Helmholtz solution on the specified arc or full tube. If a real field is desired take a nonzero real phase projection, for example the real part after normalizing the angular factor at an interior azimuth. Thus even for a prescribed \(K>0\) one cannot derive absolute **local** exclusion from the two spherical sheets for every rational tilt.

## 3. An explicit periodic test at the first even denominator beyond four

For \(\alpha=\pi/6\), \(q=6\), \(n\equiv3\bmod 6\) in the even sector, one has
\[
 P_n(L,D;\pi/6)
     =\frac{3\sqrt3\,nL}{(n+1)(n+2)(n+4)(n+5)}
         \left[D+\frac43 L-2(n+3)^2+4\right].                   \tag{G5}
\]
Here is a direct check. The only possible monomials are \(L,LD,L^2\) by the counting of §3 of **sp5-circle.md**. Write \(B_n=(n+1)(n+2)(n+4)(n+5)\). The \(LD\) coefficient is \(3\sqrt3\,n/B_n\) by (Sph7). The single \(L\) step gives, upon division by \(\sqrt3\),
\[
        \frac1{n+1}+\frac2{n+2}-\frac4{n+4}-\frac5{n+5}
                        =-3n[2(n+3)^2-4]/B_n.
\]
For \(L^2\) one contribution is the \(LD\) calculation with the constant radial \(D\) step replaced by the constant \(L\) step. The remaining terms use two steps from \(2L(w+z)\). In shifted degree three this forces the pure correction \(h_{30}=L n/[2(n+1)(n+2)]\) by (Sph5). The two-step mixed terms and this pure correction give the additional \(L^2\) coefficient, divided by \(\sqrt3\),
\[
   \frac2{(n+2)(n+4)}-\frac1{2(n+1)(n+2)}
       -\frac{n}{2(n+1)(n+2)}
                       \left(\frac2{n+5}+\frac1{n+4}\right)=\frac n{B_n}.
\]
Steps of opposite angular sign that give zero difference of powers have zero trace multiplier. This proves (G5).

Take \(b=\sqrt{813}/(4K)\), \(c_0=\sqrt3\,b\), \(L=813/16\), \(D=1/4\). Then \(n=3\) is a root and no later resonant degree is. The construction of §2 produces an exact real analytic mirror-even solution, independent of \(y\), vanishing on both spherical sheets around **the complete circle**. It is entirely compatible with the finite angular spectrum theorem. In particular it cannot coincide with the total or fixed real projection of the prescribed transversely propagating plane-wave scattering experiment on any open exterior patch. This example is a local Helmholtz test, without an outgoing exterior or physical incident field.


Use AGENTS.md to verify the above proof for the statement.