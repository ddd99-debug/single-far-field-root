# The remaining flat defect has one absolute exponential rate in logarithmic mean

The continuation in (NC1) yields a sharper quantitative test for the same positive graph problem. For a bounded holomorphic function $Z$ on $\Re u>D|u|^2$, not identically zero, there is a finite constant $\beta\ge0$ with
$$
       \lim_{r\downarrow0}\int_r^{2r}
             \left|\log|Z(u)|+\frac{\beta}{u}\right|\,du=0 .       \tag{ND1}
$$
The same holds with $u^\ell Z(u)$ for any fixed integer $\ell$, since the integral of $|\log u|$ tends to zero. In particular **the entire dyadic logarithmic loss** has a limit $\beta\log 2$ on the positive real axis. This is stronger than boundedness or an estimate along selected radii. Isolated zeros, of any allowed multiplicity, use the ordinary integrable logarithm.

Here is a proof. Compose with $u=1/(D+w)$ on the right half-plane, increasing $D$ to be positive, and normalize the resulting nonzero $f$ to have norm at most one. Let $z=a+ib'$ run over its zeros with multiplicity. By the disk Jensen formula after a Cayley map,
$\sum a/(1+|z|^2)<\infty$.
Remove their Blaschke product. In detail, in disk coordinates the factors for nonzero zeros $\zeta$ are
$(|\zeta|/\zeta)(\zeta-\xi)/(1-\bar\zeta\xi)$,
differing from one by at most $C_K(1-|\zeta|)$ on compact sets $K$ in the disk. Use $\xi$ for a zero at the origin. The product thus converges locally with exactly the specified zeros. Each finite quotient has norm at most one by the maximum principle on increasing disks, so the limiting analytic quotient has norm at most one and is zero-free. Consequently on the positive real axis
$$
       -\log|f(s)|=h(s)+
             \sum_z \log\left|\frac{s+\bar z}{s-z}\right|
$$
for a nonnegative harmonic $h$ on the right half-plane, including the zero case for $h$. For $s\to+\infty$, $h(s)/s\to\beta\ge0$. Indeed in disk coordinates $\xi=(s-1)/(s+1)$ a nonnegative harmonic function is a Poisson integral of a finite positive measure. This follows by taking a weakly converging subsequence of the measures given by its values on concentric circles times normalized arc measure, with total mass fixed by the center value. Divide the Poisson kernel by $s$ to get
$(1-\xi)^2/|\zeta-\xi|^2$ on the unit circle. For positive $\xi$ this is bounded by one and tends to the indicator of $\zeta=1$, proving the limit.

For $R\ge1$ the integral of one logarithmic factor over $[R,4R]$ divided by $R^2$ is at most $C a/(1+|z|^2)$ and tends to zero for each fixed zero. Indeed the factor is
$\tfrac12\log(1+4sa/|s-z|^2)$.
If $|z|>8R$ use separation and $\log(1+x)\le x$. For $|z|\le8R$ and $a\le R/2$ use $|s-z|\ge R/2$. In the remaining case use the integral bound $CR$ by rescaling, since the positive logarithmic singularity at $a/R$ is uniformly integrable and the numerator is at most $12R$ in the original ratio. Here $a/(1+|z|^2)\gtrsim1/R$. Summing and using dominated convergence proves a vanishing normalized integral for the entire sum. Now $s=1/u-D$ for $r\le u\le2r$ belongs to $[R,4R]$ with $R=1/(4r)$ for small $r$, and $|du/ds|\le R^{-2}$. The harmonic limit, the vanishing integral and the harmless normalizing constants prove (ND1).

In particular, under the global hypotheses of §3 of **Closing the parabolic case**, one must have (ND1) for $Z=H-H_{\rm par}$ on the positive side. This also applies to **any nonidentical pair** on the arc obtained in §1 there. Thus the pair criterion in §2 can be relaxed: it suffices that for every pair on the given open arc the difference is identically zero on a positive germ or violates (ND1) for every finite $\beta\ge0$. All subsequent parabolic conclusions then hold. For instance the common positive rotational profile
$$
        H_{\rm par}(u)+\varepsilon
            \exp[-(2+\tfrac12\sin\log(1/u))/u]
$$
with nonzero small real $\varepsilon$ and a cutoff away from zero is impossible under those global hypotheses. Its logarithmic integral has a nonconstant periodic term in $\log(1/r)$, from integrating the sine over a length $\log 2$. This profile can replace the positive perturbation in the radial construction, with no perturbation on the negative side and the same local paraboloid there. Its deviation is nowhere zero near $0^+$ and lies between two fixed exponential rates. It is flat by differentiation, but fails the faster-than-every-exponential coincidence test and does not satisfy (PA10). Thus neither the all-order jet restriction, the first-power coincidence sum, nor the uniform fast-decay exclusion detects it. On the other hand $u^2 e^{-\beta/u}$ for $\beta>0$ passes the holomorphic rate and flatness tests. These necessary restrictions do not amount to a construction of physical equality.

## A nonrotational, analytic-sided stress example

Here is a direct physical exclusion without assuming angular agreement on any subarc, a path of full circles, or a second contact condition in the proof. Write $\xi\in S^2,\ v=\xi_x$. For $h>0$ put
$$
 f(h)=\exp[-(2+\tfrac12\sin\log(1/h))/h].
$$
Set $f(0)=0$ and use the radial body of radius
$$
      R(\xi)=\frac{b}{1-v+c f(|v|)(1+\xi_z/2)},\qquad c=1/2,
              \qquad b=4 .                                        \tag{ND2}
$$
It is positive finite, smooth (the exponential is flat) and analytic on each open side including the poles. The radial order at $v>0$ is strict since only $-v$ changes under reflection. All legality and exterior connectivity conditions hold by radial parametrization, and the two radial graphs meet only on the visible orthogonal seam. The positive polar difference $b(e^2/c-1/(2+c e^{-2}))$ exceeds $\pi$. Neither side has a rotation patch about $x$. In fact rotation about another line on an open patch would also make its affine infinitesimal generator tangent everywhere on that connected analytic side. At the seam this tangency would hold to all orders for the common paraboloid, since the radial comparison $R_0=b/(1-v)$ is exactly (PA1) near the seam. By analyticity it would be tangent to the entire paraboloid. The only such rotational generators turn about $x$: insert a translation plus a skew matrix times position in the derivative of $\rho^2-2bx-b^2$ and substitute $x=(\rho^2-b^2)/(2b)$. The cubics kill rotations mixing $x$ and transverse variables, then the linear and constant terms kill translations. This contradicts the genuine angular variation on either side.

If a match held, §1 of **Closing the parabolic case** would give the half-plane extension on an open arc. At any one of its angles compare the actual graph with $H_{\rm par}$. The implicit conversion from $(v,R)$ to $(u,a)$ has, near $(0,b)$ at fixed angle, $u_v=b/\sqrt2,\ a_v=-b/\sqrt2,\ u_R=a_R=1/\sqrt2$ at the base point. Along $R_0$ the total derivative of $u$ is $\sqrt2 b$. At a common parameter $v>0$ the actual radius differs from $R_0$ by a nonzero factor bounded above and below in modulus times $f(v)$. The same comparison holds for $a-H_{\rm par}(u)$ by the mean value theorem in $R$, since its derivative tends to $1/\sqrt2$. As $v=u/(\sqrt2 b)+O(u^2)$, this yields
$$
  -\log |H(u,\theta)-H_{\rm par}(u)|
   =\frac{\sqrt2 b}{u}
     \left(2+\frac12\sin\log\frac{\sqrt2 b}{u}\right)+O(1).
$$
This contradicts (ND1). Thus (ND2) has unequal reflected far fields. The same proof works for all positive $b,c$, varying the sine amplitude in $(0,2)$, or replacing $1+\xi_z/2$ by any positive smooth mirror-even weight (the rotational and analytic observations are then not asserted). The example has all the formal parabolic jets and need not have any exact parabolic points of coincidence close to the seam on either open side. This is a range comparison with jet, exact rotational patch and rapid flatness tests. It does not claim the chamber spectrum or the other physical diagnostics are passed.
