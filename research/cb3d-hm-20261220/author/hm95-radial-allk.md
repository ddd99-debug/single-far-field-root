# Optional extension of the individual azimuthal rank to every positive frequency

This is a supplement to [hm95-radial.md](hm95-radial.md). The near-cutoff experiment only needs the quadratic comparison (R11). This additional proof removes the frequency window and the assumption $C_0=0$ in part 2 of the rank theorem there. It still assumes the exact local paraboloid (R1) and the radial Bessel incident field. It does not give high-order uniform inverse estimates.

Use the notation and proof through (R11) of that note. It suffices to treat the single reciprocal test $j=0$ at any azimuth $m>0$. We need the relative power three on the flat wall derivative in (R8). All leading exponents that occur here are $p=-2/3$ or $p=\lambda_l>0$. In particular $p\ne-2,-1$.

In (R3) expand one more coefficient using
$$
   P^2+Q^2=2+2\sqrt2 S+O(r^2),\qquad
   P^{-2}+Q^{-2}=2-2\sqrt2 S+O(r^2).
$$
Thus $V_m=v_m+w_m r\cos\theta+O(r^2)$ with
$$
              w_m=2\sqrt2(k^2-1/4+m^2).
$$
Write $\phi_p=c\cos(p\theta)$, $c=\sqrt{2/\alpha}$, also for the negative exponent. In the field, the relative cubic correction to $r^p\phi_p$ is $r^{p+3}P_{p,m}$, with
$$
      P_{p,m}''+(p+3)^2 P_{p,m}=-w_m\cos\theta\,\phi_p.
$$
Use the same angular endpoints. A direct solution is
$$
  P_{p,m}=c w_m\left(
       -\frac{\cos((p+1)\theta)}{8(p+2)}
       -\frac{\cos((p-1)\theta)}{16(p+1)}
       +\frac{p\cos((p+3)\theta)}{16(p+1)(p+2)}
                         \right).
$$
Indeed the first two denominators follow from the difference of squares and the product formula for cosines. At $\theta=\alpha$ one has $\cos(p\alpha)=0$ and $\sin\alpha=\sin(3\alpha)=1/\sqrt2$, giving zero trace. All derivatives of order one vanish at $\theta=0$. Differentiating at $\alpha$ and using $\cos\alpha=-\cos(3\alpha)=-1/\sqrt2$ gives
$$
   b_m(p):=\frac{P_{p,m}'(\alpha)}{\phi_p'(\alpha)}
     =\frac{w_m}{4\sqrt2(p+1)}
     =\frac{k^2-1/4+m^2}{2(p+1)} .
$$
Here $b_m(p)$ denotes a scalar correction, separate from the azimuthal basis function in the main note.

To justify the coefficient independently of a convergent series, for a positive leading exponent reinsert (R6) into the strip equation of §3 and subtract this cubic correction with the leading amplitude. The only new term before relative order $10/3$ in the load was the canceled linear-potential term. In fact the next homogeneous angular mode times the constant potential has order $p+4/3+2$ and the quadratic correction times that potential has order $p+4$. The first two relative particular terms and the already extracted free terms may be subtracted with cutoffs. Shift the remaining weight to $p+3+\beta$, $0<\beta<1/6$, using a previous residual weight strictly between $p+2$ and $p+8/3$. This adds just the homogeneous power $p+8/3$. For the negative leading exponent $p=-2/3$, (R7) already includes the cubic correction. The energy correction in §4 has strip forcing $O(r^{10/3})$ in addition to its potential term. After its first weight shift it is a multiple of $r^{2/3}\phi_0$ plus $E_{3/2}$. The potential applied to this energy part starts at $r^{8/3}$. Removing the leading homogeneous term, shift its weight to $5/2$ to retain the power $r^2\phi_1$ with remainder $E_{5/2}$. This also holds with a homogeneous energy solution added. Consequently for both signs the flat wall derivative in (R8), after taking out its leading term $A r^{p-1}$, has expansion
$$
  1+B r^{4/3}+a_m(p)r^2+D r^{8/3}+b_m(p)r^3+r^{3+\beta}L(t)
$$
with $L\in L^2(dt)$ on the left and some $\beta>0$. In the product the two $4/3$ terms can contribute at $8/3$, but no pair of nonconstant lower powers adds to three.

Resuming the real-annihilator argument in §6 with $j=0$, write
$$
   D_U=(1+\lambda_n)(1+\lambda_n+\delta),\qquad
   D_Z=(1-\lambda_0)(1-\lambda_0+\delta)
$$
with the common gap $\delta>0$ there. Equation (R11) and the cubic comparison just proved imply respectively
$$
  \frac{k^2+1/4}{D_U}=\frac{k^2+1/4-m^2}{D_Z},\qquad
  \frac{k^2-1/4}{D_U}=\frac{k^2-1/4+m^2}{D_Z}.
$$
The first uses $a_m(p)=-(k^2+1/4-m^2)/(2(p+1))$, the second uses $b_m(p)$ above. These comparisons are valid by strip averaging through relative order three. Adding them gives $D_U=D_Z$ since $k>0$. Yet $1+\lambda_n>1-\lambda_0>0$ even when $n=0$, so $D_U>D_Z$. This proves rank two for every positive frequency on every azimuth, under the same local geometric and radial incidence hypotheses.
