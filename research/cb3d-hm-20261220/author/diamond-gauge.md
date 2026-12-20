# A different-degree comparison without finite angular rank

HM author result. Use hm-20261220/diamond.md §§1–4 and the narrow
buried-sector hypothesis of hm-20261220/diamond-angles.md. The
exposed displacement is smooth, flat and nonzero as a germ. We
make **no** finite angular rank assumption on it. Suppose there
are two nonzero real smooth solutions as in those files, with
different meridian degrees $m<l$ and leading angular coefficients
$u=A_1,\ v=A_2$ from (D4), both nontrivial. They need not have
the same parity. Write
$$
 h=l-m,\quad t_0=(m+l)/2,\quad a=t_0+1,\quad d=(m+1)(l+1),
 \quad \mu=k^2 a_{\rm rim}^2+1/4 .
$$
Here $h,a$ are constants, distinct from the graph and radius of
diamond.md. Define a real meromorphic function by
$$
 Q=\sigma'+\sigma^2+\mu,\qquad
 \sigma=\frac{(l+1)u'/u-(m+1)v'/v}{h}.
$$
All primes up to the coordinate change refer to the original angle
$\phi$. Equivalently $Q=A''/A+\mu$ with
$A=(u^{l+1}/v^{m+1})^{1/h}$ on any ordinary local branch.

**Theorem.** Each of the following circumstances is impossible.

1. Both $u$ and $v$ are nowhere zero on the real circle and $Q$
   has no multiple zero there. In particular $Q$ may change sign.
   A nowhere vanishing $Q$ qualifies.
2. At some real angle $\phi_0$ let $r,s$ be the vanishing orders
   of $u,v$ (zero for a nonvanishing value). Put
   $$
     b=((l+1)r-(m+1)s)/h,\quad c_*=b(b-1),\quad
     \kappa=(r-s)/h,\quad \gamma=(r+s-1)/2.
   $$
   Suppose $c_*\ne0$ and either $c_*\ne d\kappa^2$
   or $\gamma\notin\mathbb Z$.

Consequently the equal-degree reduction in diamond-angles.md for a
common-parity pair can be followed by these tests on the resulting
different-degree pair. Under the physical gluing and $J$ symmetry
of that theorem, the two true quadratures would supply this pair.
The restrictions here are on their **actual** leading angular
coefficients. No independent choice of an auxiliary pair or of
pressures is asserted. In particular these exclusions alone do
not decide the physical experiment on an arbitrary graph.

## 1. Exact factorization

Use (V4) in diamond-variable.md with its cutoff. At a Mellin frequency
$z=n+i\tau$ put $\lambda=z+t_0$, $g=uv$, $W=uv'-vu'$ and
$$
 C=\frac{v(u''+\mu u)}{m+1}-\frac{u(v''+\mu v)}{l+1}.
$$
For the moment work in the original physical angular derivative
at fixed radius. Then (V4) has the expression
$$
 \mathscr L_z X=-h(gX')'+2\lambda W X'
       +\big[(\lambda^2-a^2)C+(\lambda-a)W'\big]X.         \tag{F1}
$$
To check this, $d C=l vLu-m uLv-W'$ for
$L=\partial_\phi^2+\mu$, while $(z+m)(z+l)-d=\lambda^2-a^2$.
The linear derivative coefficient is
$2(z+m)uv'-2(z+l)vu'=2\lambda W-hg'$.

Locally put $\psi=\sqrt g\,(u/v)^{\lambda/h}X$.
One obtains the identity
$$
 \sqrt g\,(u/v)^{\lambda/h}\frac{\mathscr L_z X}{h g}=
         \left[-\partial_\phi^2-\mu+
                \frac{\lambda^2-h^2/4}{d}\,Q\right]\psi.     \tag{F2}
$$
Indeed for $e=g'/(2g)$ and $b_0=W/g$ one has
$$
   \sigma=e-a b_0/h,\qquad C/(h g)=Q/d-b_0^2/h^2.
$$
The first derivative in (F1) divided by $h g$ has coefficient
$2(\lambda b_0/h-e)$. The potential after eliminating it is
$$
 (\lambda b_0/h-e)^2-(\lambda b_0/h-e)'
  +(\lambda^2-a^2)C/(hg)+(\lambda-a)(b_0'+2eb_0)/h.
$$
Inserting the two identities gives (F2), using $a^2-h^2/4=d$.

This formal change alone would permit a disastrous exponential
loss in $n$ and $\tau$. Instead apply diamond-variable.md first
with $r_{\rm physical}=\rho(\theta)s_{\rm new}$, where here
$r_{\rm physical}$ denotes its unscaled trace parameter. The
transformed angular derivative is
$\Phi'^{-1}(\partial_\theta-z\rho'/\rho)$.
Thus the multiplier in (F2) on the transformed input becomes
$\sqrt g\,(u/v)^{\lambda/h}\rho^{-z}$. Only its logarithmic
derivative enters. There is no estimate of a norm by such a
potentially large multiplier.

## 2. Real circle with a real turning potential

If $uv$ has no zeros, change the signs of the two solutions as
needed so $u,v>0$, and use
$\Phi(\theta)=\theta,\ \rho=(u/v)^{1/h}$.
The multiplier is now $B=\sqrt g\,(u/v)^{t_0/h}$, a fixed bounded
function bounded away from zero. The residual is $hg B^{-1}$
times the right side operator of (F2) applied to $B X$.
There is no real eigenvalue restriction on $\mu$.
The operator is precisely that of diamond-gap.md since
$\lambda^2-h^2/4=(z+m)(z+l)$. The real $Q$ cannot vanish
identically in this case because positive periodic $A$ cannot
satisfy $A''+\mu A=0$ for $\mu>0$, by integration. Under condition
1 its zeros are at most simple. Choose the real weights of (G1)
in each large interval allowed in diamond-variable.md. The lower
bound $c n$ at every $\tau$ contradicts (V4) by Plancherel.

## 3. A pole on the complex angular circle

Suppose condition 2 holds. In a small complex disk about $\phi_0$
we have $Q=c_*/(\phi-\phi_0)^2+O(1/|\phi-\phi_0|)$. There is a
holomorphic coordinate $w$ with $w(\phi_0)=0$, $w'(\phi_0)=1$ and
$$
                   Q(d\phi/d\log w)^2=c_* .
$$
Indeed choose the branch $\sqrt{Q/c_*}$ with residue one, subtract
$1/(\phi-\phi_0)$, integrate the regular part from $\phi_0$ and
multiply its exponential by $\phi-\phi_0$. Work on
$w=\eta e^{i\theta}$ with a fixed sufficiently small $\eta>0$,
so $\Phi(\theta)=\phi(w)$ is an analytic periodic local change
with nonzero derivative. Put
$$
 \omega=\log w,\qquad J=d\phi/d\omega,\qquad
             u/v=C_0 w^{r-s}F(w),\quad F(0)=1,\quad C_0\ne0 .
$$
Take $\rho=F(w)^{1/h}$ on the branch near one, which meets the
sector conditions for sufficiently small $\eta$. Use (F2) and
divide its new dependent variable by $\sqrt J$ to remove the
first derivative in $\omega$. In detail, for $T=J_\omega/J$,
$$
 J^{3/2}\left[-\partial_\phi^2-\mu+
       (\lambda^2-h^2/4)Q/d\right]J^{1/2}
 =
 -\partial_\omega^2+T^2/4-T_\omega/2-\mu J^2+
                      c_*(\lambda^2-h^2/4)/d .
$$
The combined multiplier on $X$ after division by $\sqrt J$ is,
up to an irrelevant constant,
$$
 w^{\gamma+\kappa\lambda}\, B(w),\qquad
 B=\left(\frac{g}{w^{r+s}}\frac wJ\right)^{1/2}F^{t_0/h}.
$$
Here $B$ is a fixed analytic unit. All choices of roots are
local for the calculation and $B$ can be chosen on the disk.
Conjugate out the power of $w$ by differentiating it, without any
estimate on its size. The resulting periodic operator on $B X$ is
$$
 -(\partial_\omega+\gamma+\kappa\lambda)^2+
              c_*\lambda^2/d+V(w),\qquad
 V=T^2/4-T_\omega/2-\mu J^2-c_* h^2/(4d).                    \tag{F3}
$$
The residual multiplier is $hg J^{-2}B^{-1}$, fixed and bounded
away from zero on this circle. Since $\partial_\omega=-i\partial_\theta$
and $V$ is bounded, it suffices to bound the constant symbol
$$
       -(j+\gamma+\alpha_+\lambda)(j+\gamma+\alpha_-\lambda),
       \qquad \alpha_\pm=\kappa\pm\sqrt{c_*/d},\quad j\in\mathbb Z .
$$
The two slopes are distinct. For a nonzero slope $\alpha$ the
minimum modulus of its factor over all $\tau$ equals
$$
 |\alpha|\left|n+t_0+(j+\gamma)\Re(1/\alpha)\right|.
$$
If $\Re(1/\alpha)=0$ this is already large. Otherwise exclude
small fixed neighborhoods of the real arithmetic progression
where it vanishes. A zero slope is allowed only with
$\gamma\notin\mathbb Z$, giving a fixed lower bound in that case.
We may therefore choose real weights on each interval
$[n_0,2n_0]$ as in diamond-variable.md, with
$|\sin(n\pi/2)|\ge1/2$ and both factors uniformly separated from
zero. The excluded fraction due to the two progressions is as small
as desired by choosing the fixed neighborhoods small enough.
At least one factor has size $\ge|\alpha_+-\alpha_-||\lambda|/2$
by subtracting them. The symbol is bounded below in modulus by
$c n$, uniformly in every integer $j$ and every real $\tau$.
Parseval on the entire circle and absorption of the bounded $V$
yield the required lower bound for (F3), again contradicting (V4).

## 4. Tests of limitations

A simple zero of only one pressure coefficient has
$(r,s)=(1,0)$ or $(0,1)$. Both give $c_*/d=\kappa^2$,
$\gamma=0$, and the constant mode in (F3) has no large term.
In fact $V(0)=0$ then, because $T(0)=1$ and
$c_*h^2/d=(r-s)^2=1$. Thus an attempt to use the same two-slope
argument at such a zero fails exactly. A common simple zero gives
$b=1$ and $c_*=0$, so the pole normalization itself fails there.
If $Q$ has a higher turning zero on a real no-pressure-zero circle,
the simple-zero concentration test of diamond-gap.md is no longer
available. None of these failures supplies a physical pair.

The comparison does not convert general smooth nonanalytic graphs
to finite rank, impose absence of pressure zeros, or identify the
fields across a hidden aperture. In the real experiment the input
remains the fixed pure plane. The local mechanism is more general:
whenever two independent smooth quadratures with these differing
degrees and angular properties are supplied by gluing, they are
excluded. A single real matching branch does not supply those data.
