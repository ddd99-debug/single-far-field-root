# Stress test of a proposed aperture substitution for R998

This tests only whether the mixed illumination mechanism of R998 can be retained by using a compact HM aperture. Neither the old nested route nor any further illumination is proposed. A physical HM aperture supplies an interior trace, not an extra incoming plane. The two conversions below both have obstructions.

First, a free outgoing compact layer cannot cancel a nonzero entire incident Herglotz wave on an open set connected through its source-free complement to infinity. Continuation would make that entire wave outgoing, hence zero. In particular the literal disk layer from [mirror-lens.md](mirror-lens.md) cannot subtract the belt of R998 there. A more permissive test uses its outgoing-minus-incoming standing-wave part, which **is** entire. Write $Hf(X)=\int_{S^2}e^{i\omega\cdot X}\,df(\omega)$. For a compact density $\lambda$ the standing difference is
\[
  (G^+-G^-)*\lambda=\frac{i}{8\pi^2}H[\widehat\lambda(\omega)d\omega]
\]
by integration of the plane waves. Even this artificial option has a physical whole-wall obstruction on the fixed seed pair.

Assume exactly the input properties in R998. At $k=1$ two fixed coaxial walls $C\Subset D$ near its seed spheres have a common true field for $\delta_d+h\,d\omega$, where $h\ne0$ is smooth and zonal on $0<\alpha\le\omega\cdot d\le\beta<1$, zero elsewhere, and $d=e_3$. Their real zonal Dirichlet shell space at 1 is two-dimensional. This last hypothesis in R998 comes from the isolated zonal degrees 0 and 3, persistence of their rank-two window, and independence of the actual two phases by the nondecaying unit plane. The argument here is conditional on those seed properties, and does not construct new matched walls.

Write $q_D[f]$ for true outward material pressure of the total with incident $Hf$. Let $P$ be the **full** complex normal trace space on the outer wall of shell Dirichlet states at 1. For sources supported in a fixed ball and bounded by $M$ as functionals on $C^s$ of that ball, $s$ fixed, put $g(\omega)=\widehat\lambda(\omega)$, allowing fixed scalar factors. Then for constants depending on the pair, support and $s$,
\[
       \operatorname{dist}_{L^2(\partial D)}
                (q_D[\delta_d+g\,d\omega],P)\ \ge c(2+M)^{-C_*}. \tag{A1}
\]
This includes aperture densities of bounded $L^2$ norm. The bound is for the one fixed seed geometry.

To prove it, average everything about $d$. This contraction preserves $P$ and replaces $g$ by its zonal average. Write $q=q_D[\delta_d+h\,d\omega]$. The averaged competing pressure from $P$ must be $Aq+B\bar q$. Indeed the two real shell phases are independent, and span by the rank. If the original error is $\epsilon$, the outgoing single layer of the averaged error on a fixed ball about the origin strictly in $D$ has norm $\le C\epsilon$. With FF4 write $F=-\widehat{q\,dS_{\partial D}}$, $\mathcal Rf(\omega)=\overline{f(-\omega)}$. On that ball this layer is precisely $H\nu$, where
\[
 \nu=(1-A)\delta_d-B\delta_{-d}
      +[G-Ah-B\mathcal Rh]\,d\omega,\qquad
 G=g+i B\,\mathcal R F/(8\pi^2).
\]
Indeed each incidence equals the outgoing layer of its physical pressure in the material by the zero-extension Green identity. Conjugating the identity for $q$ uses the incoming layer instead. The displayed standing-wave difference converts it to the outgoing layer of $\bar q$ and gives the stated sign.

Put $t=\omega\cdot d$ and $L=1+|A|+|B|$. For polynomials $p_N(t)$ of degree at most $N$,
\[
 |\langle\nu,p_N\rangle|\le\epsilon\,e^{C(N+1)\log(N+2)}
                                      \|p_N\|_{L^\infty[-1,1]} .
\]
Indeed monomial moments are the derivatives of $H\nu$ along the axis at zero up to unit factors. The interior analytic estimate on a smaller ball bounds the derivatives of order $j$ by $C^{j+1}j!\epsilon$ by Green's formula with interior sphere data. Polynomial coefficients of a unit-sup polynomial cost at most $C^{N+1}$ by interpolation at equally spaced points, whose individual denominator products are $(2/N)^N j!(N-j)!$. Also $G$ has zonal polynomial approximants $P_n$ of degree $n$ with uniform error
$E_n\le C(M+L)(C/n)^n$.
Taylor expansion of the compact source exponentials and their first $s$ spatial derivatives proves this. The zonal average of a polynomial on the sphere is polynomial in $t$ by averaging the transverse powers.

Let $J_0=[-\alpha/2,\alpha/2]$. Every such $P_n$ satisfies $\|P_n\|_\infty\le C_0^{n+1}\|P_n\|_{L^2(J_0)}$ on $[-1,1]$. Select $n+1$ equally spaced small disjoint subintervals of $J_0$ of length comparable to $1/(n+1)$ with comparable gaps. In each take a point where the value is at most the root mean square there. The same interpolation argument with separated points gives the bound. Test $\nu$ with $(1-t^2)^k\overline{P_n(t)}$, $k=\lceil K n\rceil$, and put $S=\|P_n\|_\infty$. The atoms vanish, the two belts cost at most $CL S(1-\alpha^2)^k$, and the polynomial-square integral is at least $c(1-\alpha^2/4)^k C_0^{-2(n+1)}S^2$. Dividing by $S$ if nonzero yields, with $K$ fixed sufficiently large, for all large $n$,
\[
      S\le C e^{-n}L+e^{C_K n} E_n
                    +\epsilon e^{C_K n\log(n+2)} .
\]
The four measures $\delta_d,\delta_{-d},h\,d\omega,\mathcal Rh\,d\omega$ have disjoint supports and are nonzero zonal measures. A fixed finite list of polynomial moments distinguishes their entire span by polynomial density and finite dimension. Hence $L\le C(\epsilon+S+E_n)$, since $|1-A|+|A|\ge1$. Choose $n$ at least a sufficiently large constant and of order $\log(3+M)/\log\log(10+M)$ with a sufficiently large fixed factor. Both error terms in $E_n$ and the $e^{-n}L$ term are absorbed, giving (A1).

Thus an aperture-supported standing correction, even if incorrectly offered as adjustable illumination, cannot reproduce that fixed two-wall mechanism. This does not decide what different hidden-chamber geometry can realize with the actual unit plane, nor identify an arbitrary HM field with a free planar layer without the separate continuation proof.

