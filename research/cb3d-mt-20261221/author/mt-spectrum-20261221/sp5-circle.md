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
