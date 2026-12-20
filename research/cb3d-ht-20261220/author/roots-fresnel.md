# A logarithmic cost of an actual long forward ray

## 1. Physical statement

Use the same single plane, true matched half-turn walls and dimensionless lengths as [roots-height.md](roots-height.md). No smallness of the excess width is assumed unless specifically stated. Retain
\[
 L=\max_{\bar O}|x|,\qquad W=\max|b-a|,\qquad N=\int_Q |x|\,|U_A|^2\,dx,
 \qquad H_-=\max_{\bar O\cap\{x_3\le0\}}|x|.
\]
For **any** maximizing ray $\omega$, let $\nu=L(1-\omega_3)$, $\ell=\log(2+L)$ and $A_0=(WN)^{1/2} L^{-3/4}$. There is a numerical $c>0$ such that
\[
    A_0\ \ge\
       c\left(\ell^{1/4}+
          \frac{\ell^{1/2}}{(\nu+\ell^{-1})^{1/4}}\right).           \tag{H8}
\]
In particular $WN\ge c L^{3/2}\sqrt{\ell}$, improving (H1) by a factor tending to infinity. When the forward axial ray itself has maximum radius, the factor is $\ell^{3/2}$. For the near-minimum widths of (P2) in [polar.md](polar.md), with $\epsilon=1-\pi^2/W^2$,
\[
                 L\ell^{1/3}\le C\epsilon^{2/3}H_-^2 .              \tag{H9}
\]
For a forward axial maximizer this strengthens to $L\ell\le C\epsilon^{2/3}H_-^2$. In particular a fixed positive fraction of the earlier scale $\epsilon^{2/3}H_-^2$ cannot be attained along a matched sequence with $L\to\infty$.

The proof uses a positive frequency variable, the squared transverse distance of the **true pressure**, not positivity of the pressure itself. It uses the zero extension on a whole segment inside the solid. A single interpolated far amplitude or one point contact would not give that information.

## 2. Bounds on the full physical measure

Use (H3)–(H5) and write
\[
          p_y=|y-(\omega\cdot y)\omega|,\qquad
          d\mu(y)=\frac{e^{-i\omega\cdot y}}{4\pi L}\,d\beta(y),
          \qquad \lambda_y=\frac{p_y^2}{2L}\ge0 .
\]
All estimates below apply to the total variation of this possibly complex measure. For $P\ge1$ and $B\ge1$,
\[
 \begin{split}
 |\mu|\{p_y\le P\}&\le C A_0\sqrt{P/\sqrt L},\\
 |\mu|\{|y|\ge B,\ p_y\le P\}
                  &\le C A_0 L^{-1/4} P/\sqrt B .                 \tag{H10}
 \end{split}
\]
Indeed use nonnegative cutoffs in (H3), enlarged to $p_y\le 2P$, $|y|\ge B/2$ as appropriate, with uniformly bounded first two derivatives. They may be made compactly supported outside the housing. Write $y=s\eta$ and $\sigma=|\omega\times\eta|$. On the enlarged tube $s\le 2P/\sigma$ except in two null directions. By Cauchy–Schwarz with the $N$ weight, the squared estimate before the factor $C N/L^2$ costs at most
\[
       \int_{Q\cup\mathscr R Q,\ p_y\le 2P}|y|^{-1}dy
                      \le C W\int_{\mathbb S^2} P/\sigma\,d\eta
                      \le C W P .
\]
In the second case the angular integral is restricted to $\sigma\le 4P/B$ and the bound is $C W P^2/B$. This proves (H10), and in particular
\[
                    |\mu|\{\lambda_y\le D\}
                       \le C A_0(D+L^{-1})^{1/4},\qquad D\ge0 .    \tag{H11}
\]
There is no assumption bounding the separate densities on steep walls.

## 3. A uniform oscillatory approximation with power accuracy

Set $G(z)=\int e^{i\lambda_y z}\,d\mu(y)$, entire at each geometry, with nonnegative frequencies. Uniformly in $\nu$, for a test $\chi$ of bounded variation supported in $[1/2,3/4]$ with supremum plus variation at most one,
\[
 \left|\int\chi(t)\left[1-t^{-1}e^{i\nu t}G(1/t)\right]dt\right|
                  \le C A_0 L^{-1/20}                               \tag{H12}
\]
for large $L$. The constant is independent of the chosen test. We include the tails to avoid replacing the prescribed plane by a paraxial model.

The exact identity on the interior ray is
\[
              1=\int \frac L{D_y(t)}
                   e^{i[D_y(t)-Lt+\omega\cdot y+\nu t]}\,d\mu(y),
                  \qquad D_y(t)=|Lt\omega-y|.
\]
It follows from (H3) since the radius in that direction is $L$. Insert the unit-scale cutoff from (H5) in the exact kernel. The removed part integrated against $\chi$ costs at most $C\sqrt N/L\le C A_0 L^{-1/4}$ since $W>\pi$. For $|y|\le B=L^{5/8}$, Taylor's formula gives
\[
  \frac L{D_y}=t^{-1}+O(L^{-3/8}),\qquad
  D_y=Lt-\omega\cdot y+\lambda_y/t+O(L^{-1/8}).
\]
Here the cutoff is one. By (H10) the mass in this ball is at most $C A_0 L^{1/16}$, so the total error is at most $C A_0 L^{-1/16}$.

For $|y|>B$ the normalized $t$ integral of the cut-off exact kernel is at most $C(1+\log L)$ in modulus, and for $p_y\ge\sqrt L$ it is at most $C\sqrt L/p_y$ by the curvature estimate of §3 in [roots-height.md](roots-height.md). That proof permits a test of bounded variation, using Stieltjes integration by parts or smooth approximation without increasing total variation. The curvature is independent of the linear phase. The approximating kernel $t^{-1}e^{i\nu t+i\lambda_y/t}$ satisfies both bounds as well, since the second derivative of the phase is $2\lambda_y/t^3$. On $p_y\le\sqrt L$ the second bound of (H10) gives mass at most $C A_0 L^{-1/16}$. On $2^j\sqrt L\le p_y\le 2^{j+1}\sqrt L$ it gives the same bound times $2^{j+1}$, canceled by the curvature estimate. There are $O(1+\log L)$ shells. Thus the total error is at most $C A_0 L^{-1/16}(1+\log L)$, proving (H12).

## 4. A complex average that keeps its angular cancellation

Choose a nonnegative smooth $\eta$ supported in $4/3<q<3/2$ with integral one. For $\Im z>0$ define
\[
 \begin{split}
       D(z)&= e^{-i\nu/z}-B(z),\\
       B(z)&=z\int\eta(q)\,q\,e^{-i(1-1/q)\nu/z}G(qz)\,dq .
 \end{split}                                                       \tag{H13}
\]
In this section $B(z)$ denotes the averaged term, not the radius used in §3. For real $1\le x\le6/5$, the substitution $t=1/(xq)$ in (H12) uses tests with uniformly bounded supremum and variation. Multiplying by $e^{-i\nu/x}$ gives
\[
                |D(x)|\le C A_0 L^{-1/20}.                          \tag{H14}
\]
The factor $1-1/q>0$ ensures damping of the incident compensation in the upper half-plane. We claim for $h=|z|\le4$ and $\Im z\ge0$, $z\ne0$,
\[
                 |B(z)|\le C A_0\, h\,(\nu+h)^{-1/4}.              \tag{H15}
\]

Indeed write $z=h e^{i\theta}$. At fixed $\lambda=\lambda_y$ the combined phase in the integral for $B/z$ has real and imaginary parts
\[
 \cos\theta\,[\lambda h q-(1-1/q)\nu/h],\qquad
 \sin\theta\,[\lambda h q+(1-1/q)\nu/h].
\]
After integrating against $\eta(q)q$, the bound is
\[
                         C(1+\lambda h+\nu/h)^{-1/2}.
\]
For $|\cos\theta|\le1/2$ use exponential damping. Otherwise the damping factor is bounded by one and monotone in $q$, so the amplitude has bounded variation. If $\lambda h\ge 2\nu/h$, the real derivative is bounded below in modulus by $c\lambda h$ and is monotone. Integrate by parts or use the trivial bound for small parameters. In the remaining case the modulus of the second derivative is bounded below by $c\nu/h$, so the second-derivative test gives the claim. Decomposing $\lambda$ dyadically from $(1+\nu/h)/h$ upward and using (H11) now gives
\[
 |B(z)|\le C A_0 h\, h^{-1/4}(1+\nu/h)^{-1/4}
                 \sum_{j\ge0}2^{-j/4},
\]
which proves (H15). In particular (H14) at real $x$ and (H15) imply either $A_0\ge cL^{1/20}$ or
\[
                            A_0\ge c(1+\nu)^{1/4}.                  \tag{H16}
\]

## 5. Propagation to the edge of the half-disk

We can suppose $A_0<L^{1/40}$ and $L$ large since the complementary range gives (H8) immediately. Divide $D(z)$ by
\[
                         1+A_0(-iz)(\nu-iz)^{-1/4}
\]
with the branch from the positive real axis. The second summand has nonnegative real part, as the argument of $\nu-iz$ lies between zero and the argument of $-iz$. The modulus of this denominator is comparable to $1+A_0 h(\nu+h)^{-1/4}$. The quotient is holomorphic and bounded by a numerical constant throughout the upper half-disk of radius four by (H15); on $[1,6/5]$ it is bounded by $C L^{-1/40}$ by (H14).

For $|z|\le1/2$, $y=\Im z>0$, the harmonic measure of this real interval in the half-disk is at least $c y$. Indeed $z+16/z$ maps the upper half-disk conformally to the lower half-plane. The magnitude of the imaginary part of the image is $y(16/|z|^2-1)$, and the squared distance to a fixed point of the image interval is at most $C/|z|^2$. Integration of the Poisson kernel proves the bound. The two-constants principle for the logarithm of the quotient gives
\[
               |D(z)|\le C\big[1+A_0 h(\nu+h)^{-1/4}\big]
                                              L^{-c y}.            \tag{H17}
\]
One exceptional boundary point $z=0$ does not affect this principle for a bounded holomorphic function. For instance map to the disk and apply the subharmonic Poisson inequality on smaller concentric disks, then take the upper limit using the uniform upper bound.

Take $y=K/\log L$ with a sufficiently large fixed numerical $K$. If $\nu\ge 1/(16y)$, (H16) already gives both terms in (H8). Otherwise use
\[
                        z=\sqrt{\nu y}+iy .
\]
Then $|z|^2=y(\nu+y)$, $|z|\le1/2$ for large $L$, and $|e^{-i\nu/z}|=\exp(-\nu y/|z|^2)\ge e^{-1}$. Equations (H13), (H15) and (H17), with $K$ fixed large enough, force
\[
              A_0 h(\nu+h)^{-1/4}\ge c.
\]
Since $h\ge y$ this implies
\[
                A_0\ge c\, y^{-1/2}(\nu+y)^{-1/4}.
\]
Together with $\nu<1/(16y)$ this gives both terms in (H8). Bounded $L$ is covered by (H1) with numerical constants. For (H9) use $N\le C\epsilon H_-^3$ from (P2) as in the proof of (H2). The two stated conclusions follow.

The argument survives arbitrary complex cancellations in the wall pressure and all its angular orders. It neither bounds the true maximum radius linearly by $H_-$ nor proves absence of matching at every scale. In particular it cannot be applied to an arbitrary prescribed mixture by retaining the same demodulated number one or the compensation factor in (H13).
