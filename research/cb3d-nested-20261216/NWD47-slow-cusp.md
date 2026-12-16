# NWD47-5. Arbitrary analytic terminal germs with relatively slow companion motion

Retain the geometry and infinite opening in NWD47-1, including convergence of the ordinary companion to $b_*$. Here no regularity, curvature or order condition is imposed on the parameter germ beyond the genuine analytic nonaffineness of N323 and N325. Denote the real axial parameter of this companion by $b(s)$ at physical log time $s$. We exclude the following alternative:
\[
 b(s)\ne b_*\ \text{eventually},\qquad
       \sup_{0\le t\le1}
       \left|\frac{b(s+t)-b_*}{b(s)-b_*}-1\right|\longrightarrow0 .   \tag{1}
\]
In particular the conclusion includes a one-sided analytic cusp of any exponent, whether below or above two. The relative slowness in (1) is an extra condition, not a consequence of ordinary convergence. It is required only here, not in the regular curved case of NWD47-3.

## 1. Normalization on one real side of a cusp

Take the genuine anchor and signs of NWD47-1. By (1) the parameter stays on one side, and $|b(s)-b_*|\ge c_\delta e^{\delta s}$ for each $\delta>0$ by telescoping the unit comparisons. The limiting parameter germ is real in the two quadratures by the $O(e^s)$ exact profile error: a nonzero imaginary component would have a finite-order zero, contradicting that lower bound. Translate its limiting value to zero. By taking real linear coordinates the parametrization on the selected side has the form
\[
              a_0=z^l,\qquad w_0=\gamma z^m+O(z^{m+1}),
                     \qquad z>0,\quad m>l\ge1,\quad\gamma>0 .
\]
Indeed choose the first nonzero Taylor vector and then an independent one, which exists by genuine nonaffineness. Take the analytic $l$th root of the first coordinate on the selected side as the local real parameter $z$. Put $\beta=m/l>1$. On the positive $a_0$ interval the graph $\psi(a_0)=w_0$ has the convergent power series in $a_0^{1/l}$ starting at exponent $\beta$. The true first coordinate $a(s)$ also obeys (1) with limiting value zero and is positive. The second is
\[
              w(s)=\psi(a(s))+R_0(s),\qquad
                   |R_0|+|R_0'|\le C e^{3s/4} .                     \tag{2}
\]
For the derivative estimate use the original error with log derivative $O(e^s)$, bounded first derivatives of the compact parameter and the profile, and $|\psi''(u)|\le C(1+u^{-1})$ on this side; the lower bound above for both first coordinates permits the stated exponent.

Set $M=m+4$, $P=256M$, $\epsilon=1/(100M)$. Take (2) of NWD47-1 with these exponents. Such maximizing centers tending to $-\infty$ exist just as in NWD47-3, since exponential decay of first-coordinate deviations would give exponential decay of $a$ itself by overlap and its zero limit, contradicting the relative lower bound. Write $A=\bar a$ for the mean and
\[
  L=A/h\to\infty,\quad f(t)=\frac{a(r+t)-A}{h},\qquad
  f_2(t)=\frac{w(r+t)-\psi(A)-\psi'(A)(a(r+t)-A)}
                     {h^2\psi''(A)/2}.
\]
The first limit follows from (1), and $\|f\|_\infty=o(L)$ on each compact translated window. The normalizing denominator is positive and at least $c h^{M}$ since $\psi''(A)\asymp A^{\beta-2}$ and $A\ge h$.

Define $\Psi(x)$ by substituting $a=A+hx,\ w=\psi(A+hx)$ in the normalized second coordinate. Extend $\psi$ by zero to the negative first axis and by a smooth cutoff past the fixed small positive interval; this is $C^1$ everywhere. Uniformly for real $x$ we have
\[
 \begin{split}
 |\Psi(x)|+|x\,\Psi'(x)|&\le C |x|^2(1+|x|/L)^{M-2},\\
 |\Psi(x)-x^2|+|x(\Psi'(x)-2x)|&\le C |x|^3/L\qquad (|x|\le L/2).    \tag{3}
 \end{split}
\]
On $|x|\le L/2$ use the third derivative bound $C A^{\beta-3}$ on the segment. Outside it use $\psi(u)=O(|u|^\beta)$ and $\psi'(u)=O(|u|^{\beta-1})$ on the extended axis. These estimates explain why the cusp need not admit an analytic graph through zero in the first coordinate.

The normalized inputs and the actual opposite profiles $G_1,G_2$ in NWD47-1 obey (3) there with $P/M$ and polynomial and exponential weight of degree $M$ in the second-coordinate bound. Indeed use (3) here, overlapping means, and $e^{3(r+t)/4}h^{-M}$ from (2). On $r+t$ below a fixed cutoff the latter is bounded by $C e^{M\epsilon |t|}$ by $h\ge c e^{\epsilon r}$. For the upper fixed range use the crude $C h^{-M}$ estimate. For $G_j$ use (7) there with $h^{-M}$ in the second error. The same proof yields
\[
  g=G_1=\mathcal S f+o(1),\qquad
  G_2=\mathcal S f_2+o(1)                                           \tag{4}
\]
with errors tending to zero in local $C^1$. Hence $z=f-i g$ and $w_1=f_2-i G_2$ have localized negative-part derivative estimates of NWD47-2 §2 in $L^P,L^{P/M}$ respectively. Both real first entries $f,g$ are uniformly in local $L^P$, and on each compact interval
\[
       \int \frac{|g|^{P+j}}{L^j}\longrightarrow0
                   \quad\text{for each fixed integer }j>0 .         \tag{5}
\]
Indeed use the same estimate for $f$ on a buffered window by the $o(L)$ sup and the local $L^P$ bound. Apply the Hilbert estimate at exponent $P+j$ in (4); the smooth remote terms are bounded by the original envelope independently of $L$.

## 2. A signed primitive at the true moving endpoint

We need more than the vanishing size of the two square defects. Write
\[
             d_f=f_2-f^2,\qquad d_g=G_2-g^2 .
\]
They tend to zero in local $L^{P/2}$, and the primitives of $f\,d d_f$ and $g\,d d_g$ tend to zero in local $L^1$ modulo constants. Here the differentials are in the translated late time. For the first statement concerning $f$, use (2)–(3) and the primitive
\[
             J(X)=\int_0^X v\Psi'(v)\,dv
                 =X\Psi(X)-\int_0^X\Psi(v)\,dv .
\]
The primitive of the graph contribution to $f\,d d_f$ is $J(f)-2f^3/3=o(1)$ in local $L^1$ by (3); the separate smooth error tends to zero with derivative.

For the opposite member use the actual (10)–(11) of NWD47-1 with the new normalization, unchanged because the enlarged second-input growth exponent remains $M\epsilon=.01$. At every earlier position $p$ with $t=\phi(p)-r$ in the window,
\[
 F=f(p-r)=g(t)+E_1(p),\qquad
 G_2(t)=\Psi(F)+R(p)-E_2(p),\quad
 |R|+|R'|\le C e^{3p/4} h^{-M}.                                    \tag{6}
\]
In particular $|F-g|=o(1)$ uniformly, and (3), (5) prove $d_g\to0$ in $L^{P/2}$. In detail, on $|g|\le L/2$ the polynomial error at $g$ is $C |g|^3/L$; on its complement use (3) and the small high moments (5). Replacing $g$ by $g+E_1$ costs $o(1)$ times a polynomial using (3) and (5), and the unshifted remainders in (6) are uniformly small.

For the derivative assertion, pull back $g\,d d_g$ to each monotone piece of the earlier path. The exact differential identity from (6) is
\[
        g\,d d_g =
        d\{J(F)-E_1\Psi(F)-2g^3/3\}
               +\Psi(F)dE_1+g\,d(R-E_2).                            \tag{7}
\]
The total absolute integral of the last two terms over the full inverse set tends to zero by the cell estimates of NWD47-1 §2. In fact $\Psi(F)$ is bounded by $C(1+|F|)^M$, $|g|\le C+|F|$, and (11) there gives the integrable factor $d^{3/4}$ against moments of degree at most $M+1$, including the second input. Here $d=e^{p-r-t}$, and $e^{3p/4}h^{-M}\le C d^{3/4}$. Push the equality in $p$ forward to $t$. The left hand side gives $g\,d d_g$ by oriented degree one. The first term on the right gives the differential of the signed sum of its primitive by the same orientation rule.

We show that this signed sum tends to zero in $L^1$ without counting any fold. On each fixed regular fiber replace $F$ by $g+E_1$. The common term $J(g)-2g^3/3$ tends to zero in $L^1$ by (3), (5). The remaining expression at a position is the function
\[
           T(e)=J(g+e)-J(g)-e\Psi(g+e),\qquad e=E_1 .
\]
It vanishes at zero and $|T'(e)|\le C(1+|g|)^M$ for $|e|\le1$ by (3). At this **fixed** value of $t$ extend $E_1$ between all the inverse positions using its rectangular formula (10) of NWD47-1 with $Y=e^{r+t}$ held fixed and $X=e^p$ variable down to zero. Its total variation up to the largest inverse position is $o(1)$ uniformly. Indeed the $X$-face alone has the derivative bound
$C e^{p-r-t}(1+|f(p-r)|)$
by the proof of (11) there; this does not require a joint zero since the moving $Y$-face is absent. Integrate from $-\infty$ up to $\sup(p-r)\to-\infty$ in translated coordinates. The initial value is zero. The signs at regular inverse positions alternate in order. Therefore the absolute signed sum of $T$ is bounded by this total variation times $C(1+|g|)^M$, with vanishing $L^1$ norm. This proves the primitive assertion in (7). In particular no derivative of a fractional power at a zero was divided out, and no arbitrary complex branch of a root was selected.

## 3. Signed compactness and contradiction

Localize as in NWD47-2, multiplying $z$ by $\chi$ and $w_1$ by $\chi^2$. Where $\chi=1$ use $Z=(1-i)z$, $u=f-g$. Now the correct identities in that proof are
\[
 W=(1+i)w_1-i z^2=u^2+(1+i)d_f+(1-i)d_g,\qquad
    \Re(ZW')=\tfrac23(u^3)' + 2 f\,d_f' - 2g\,d_g'.                 \tag{8}
\]
The same first identity holds on the full circle with the squared cutoff. The $L^{P/2}$ errors and the two primitive estimates just proved are precisely what (5)–(7) of NWD47-2 require. Its argument is unchanged with $P/M>4$ for the negative derivative of $w_1$. Thus $f,g$ are strongly compact locally in $L^P$. In particular the limit retains the unit deviation. Equations (4), $d_f,d_g\to0$ and the new uniformly summable second tail give the exact equations (1) of NWD47-3. Distributional passage in (8) gives the same signed continuity argument as (2) there. The limiting growth exponent $\epsilon$ is smaller than that used there. Hence every such nonconstant limit satisfies (3) of NWD47-3, with no finite limit at either end. 

Finally apply the actual ordered means, record centers, and earlier total-length comparison of NWD47-3 §§2–3. For completeness the inputs for that argument are the same $D$ with the enlarged exponent, the positive lower normalization and no exponential decay established in §1, all-lift closeness $f(p-r)-g(t)=o(1)$ from (6), and the unrestricted forward Lipschitz bound on $\phi$. They force incompatible signs on the unit mean increment and the earlier-minus-later comparison, using Chebyshev and the telescoping denominator in (7) of that note. This is the contradiction.

This extension does not eliminate the case where the compact parameter repeatedly crosses its limiting value or has order-one relative changes on bounded log intervals at a singular or flat-curvature germ. Those alternatives are distinct from flattening of the **joint return** $\phi$, for which there was no additional assumption.
