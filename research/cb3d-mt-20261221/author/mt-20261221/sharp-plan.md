# Working target after the coupled inverse

Author plan, not a proof. Aim: a true pure-plane example paying all real (9) with the square-root one-point weight
$$
      M_n=(n!\log^{\lambda n}(e+n))^{1/2},\quad\lambda>1,
$$
so arbitrarily close to (10); actual arc nonzero, true doublet, any finite prefix. Unlike fixed-plane Kelvin the wall is allowed a real nonflat Taylor jet through every order. At $\lambda=1$ real matching follows from review-critical, and the high angular negative-side Hilbert inverse itself fails by sp7-sharp. Keep exact independent tests in this stress construction, do not present as a candidate on which these tests could disappear.

## Scales

Body of receiver.md with whole open plane patch at P replacing (K8) by tiny truncation to affine chart as a **reference only**. Real field initially $F^0$ has $q_F^0=u+3u^2+O_3$. Thus $F^0=au+3au^2-a^3+O_4$. Use auxiliary pressure and plate controls to prescribe imaginary low jet, doublet, complex prefix (both ends allowed), true outer arc, strict failed wall. Fix $N$, then the finite body. New variables $X=P+\delta(a,u,s)$; divide real field by $\delta^2$. Wavenumber $\kappa=\delta$ in scaled chart. Goal symmetric through degree three approximating
$$
        F_{\rm tar}=au+\delta(-a^3-u^3+3au^2+3a^2u).
$$
This uses only a positive shape movement $\sim u^2$ in physical graph coordinates. Use more generally $-c\delta u^3$, $c>0$.

## Fixed real reference and imaginary transmission

Let $g$ be a scaled real boundary value on the reference plane, compact support bounded independently of $\delta$, vanishing cubically on $u=w(s)$. Produce a graph $H\ge0$ smooth compact by selecting the root of a preliminary scaled real field
$$
           F=F^0_\delta+P_\kappa g+R
$$
with $P_\kappa$ the real cosine Helmholtz Poisson operator of the flat half-space and $R$ an odd-in-$a$ analytic small homogeneous field. Arrange $q(w(s),s)=F_a(0,w(s),s)=0$ wherever $g$ supported in $s$. Divide $F(\widehat u^2 h,u,s)$ by $\widehat u^3$ for $\widehat u=u-w(s)$. At $h=0$ it is $g/\widehat u^3\le0$ and derivative close to 1. $H=\widehat u^2 h$ smooth even on the crossing. The true complex field must be produced by solving a real coupled system: its real part on the reference, prescribed $\delta^2 g$ on the plane, and its imaginary part on the body with the new graph, prescribed zero, common Sommerfeld operator at the same exterior sphere. This is only an auxiliary fixed point calculation. By small pullback on imaginary part invert the coupled pair. The recomputed real part minus $F^0_\delta+P_\kappa g$ is analytic odd in $a$ by homogeneous zero trace on the fixed plane after subtraction. Real $H^1$ error $O(\delta^{7/2})$ or better in physical coordinates (lift of $O(\delta^3)$ data, imaginary source $\delta$ times gradient $O(\delta)$ on volume $\delta^3$). Thus return $R$ in scaled analytic norm on any fixed ball $O(\delta^{5/2})$ using zero trace. Use Schauder for $R$ and finite controls and high moments. At a fixed point, $H\ge0$ ensures true projection restricted to the **entire** physical exterior agrees with this construction and actual full complex data solve the prescribed homogeneous wall problem. If necessary keep the imaginary pressure value and first jet only at the reference, not as final constraints. Calibrate pressure value at final zero with a finite chart by allowing deviations $O(\delta^{3/2})$ (pressure response $O(\delta^2)$); keep first jet normalized by approximation. Spectral and prefix parameters can vary independently. All reference members have exact same real pressure through degree two.

## Axis solve

Choose fixed even nonnegative $\psi(u)$ compact and identically one near zero, large fixed $s$ extent and smooth nonnegative cutoff $\chi(s)$. Central high moment correction is potential $V$ with angular modes $|m|\ge3$ only at fixed $\rho=\sqrt{u^2+a^2}$ and $s$. It is zero through degree 2 in $u$ at the boundary axis. Put $v=u-w(s)$ and use
$$
      g=\psi(v)(- \delta \chi(s) v^3 + v^4 b(s))
                   + \text{central cutoff}\ V(0,u,s).
$$
Support of $b$ inside plateau of $\chi$; $w=0$ on a larger central interval than support of the high term. In a central box the scaled real solution minus $V$ has trace $-\delta u^3+u^4 b(s)$, and normal derivative zero at $a=u=0$. Thus analytic by cost agent's new trick ($\partial_u^5$ odd, polyharmonic-derived $Z$). Its anti-mirror angular modes 0,1,2 are automatically zero (mode 2 sine is symmetric, cosine has zero coefficient since both pure second derivatives vanish on axis). Only high modes must be paid.

Solve the true $q=0$ equation by a fixed inverse in variables $w\in H^m$, $b\in H^{m-3}$ on a large auxiliary circle. Linear part is $w+S b$, S convolution on the line with
$$
   K(t)=(2\pi)^{-1}\int_{\mathbb R} u^4 \psi(u)(u^2+t^2)^{-3/2}\,du .
$$
Its Fourier transform positive comparable to $\langle\xi\rangle^{-3}$. Torus of length L with $b=\chi_1 S_{\rm per}^{-1}(\gamma y)$, $w=(1-\gamma)y$, $\gamma=1$ near [-2,2] and compact in [-4,4], $\chi_1=1$ on large central interval and compact sufficiently far inside plateau of $\chi$, $y\in H^m$. Extend equation by using $y$ plus corrections in a cutoff equal to one on support of $g$. Image terms and $(1-\chi_1)$ errors small as $L$ large. Uniform bounds on nonlinear evaluation of Dtn at displaced $w(s)$ by expansion in $(w(s)-w(t))^j$ and the differentiated kernel. Each $\xi$-derivative of the order $j$ multiplier needed for low frequencies of $w$ relative to $b$ gains a derivative. If highest frequency is a $w$ factor put it in $H^m$, no loss since remaining kernel integrated with powers $|s-t|^{j-1}$ finite. Use a kernel estimate for low-$w$ high-$b$ by dyadic integration by parts at fixed frequency offsets. Cubic term smooth amplitude, order −2. Translation of all data on the torus implies smoothness of $y$ by the same Banach implicit map. High term not shifted, $\partial_a V$ zero on axis, so Dtn of its plane cutoff evaluated there is a smooth small separated error. Expect size $O(\delta^2+C r^p\delta)$ for $b,w$; old real pressure polynomial has no constant-in-u $O(\delta)$ error, the cubic datum is odd in $u$ at w=0. Thus nonnegative root achievable where needed.

## High inverse

V real cosine volume potential, sources in negative $a$ half-space, no modes 0,1,2 on each $(\rho,s)$, real scale $r\ll1$ in scaled variables, support $|X|\le r$; write $\xi=rX/|X|^2$, singular kernel probes $r^n |X|^{-2n-1} D_n(X) S_n(\kappa|X|)$ where $D_n$ is anti-exchange harmonic with low angular modes removed. Exact dual norm bounded below by sp7-wedge plus agent extension to projected low modes, angular weight and Helmholtz correction. Material point remainder at reciprocal order 2 log power $\lambda$ via exponential tail in Kelvin $|\xi|$, with all boundary derivatives (angular/axis cutoff). For an analytic regular field $B=F-V$ bounded in fixed ball after subtracting symmetric target, anti coefficients from order 3 cost $C r^3$ times this bound. Thus V size $O(r^3\|B-B_{\rm target}\|)$ at its main scale, $|\partial^j V|\lesssim r^{3-j}$ times bound; remote feedback small. Need ensure third-order anti cost $\ll\delta$ for negative cubic at plane: $P_\kappa[-\delta u^3\chi\psi]$ has pure $u$ odd trace, all degree three except the odd-in-$u$, odd-in-$a$ mixed term symmetric after adding $F_\delta^0$, and $\partial_u^2\partial_a$ changes by zero. Bound V by $C(\delta r+\delta^2)$ in third derivatives. Apply Schauder to analytic part or high Hilbert input with the fixed external return. Real pressure cubic movement, all real mirror jets, no permanent claim on candidate viability near other opening. At $\lambda=1$ the same inverse is impossible; must remove independent nonzero readouts and suppose different high dual range if pursuing identity.
