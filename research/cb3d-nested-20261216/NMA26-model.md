# NMA26. An analytic correspondence with two nested real walls and a nonintegral limiting slope

This is a **countertest to a projection argument only**. It is not a scattering construction. The test compacta below are specified by analytic functions which are not obtained from a physical Helmholtz solution. In particular neither the pressure identity nor the low-end two-coordinate transfer of N183 is inferred. The point is to keep the full analytic correspondence, the radial mark, the real walls, an empty intermediate terminal band, a single marked large root at each large contact, the growing-plane strip scale, and the Green reciprocity of NMA26-reciprocal, and still have a nonintegral limiting mean number of large roots.

## The marked curve

Choose $0<\beta<1/4$, $R$ a sufficiently large fixed constant,
$\lambda=R^4/\beta^4$, $c=3R$. On the radial cover $s^2=xy$ of the twice punctured product use the reduced divisor
\[
       s\left[e^{(1/x+1/y)/2}
        +\lambda(e^{\beta/x}-1)^2(e^{\beta/y}-1)^2\right]=c.           \tag{1}
\]
It is symmetric in the coordinates, real under conjugation, with at most one possible mark over each $(x,y)$. In $w=1/x$, $v=1/y$ the equation on the base is $Q(w,v)^2-c^2wv=0$, where $Q$ denotes the bracket in (1). The mark is recovered by $s=c/Q$. At $w=0$ this entire expression is $e^v$, and similarly at $v=0$. Thus no projection is constant on a component, and $|y|\to\infty$ forces $x\to0$ uniformly, with the same conclusion after interchange.

Set
\[
     h(x)=xe^{1/x},\qquad Y(x)=c^2/h(x),\qquad
     A(x)=\sqrt x\,e^{1/(2x)},\qquad E(x)=\sqrt x\,(e^{\beta/x}-1)^2 .
\]
Locally (1) is $A(x)A(y)+\lambda E(x)E(y)=c$ with the mark fixing the product of the square roots. On the real slice $x=z+i\rho$, $y=\bar x$, $s=|x|$, this reads $|h(x)|+\lambda |E(x)|^2=c$. Write $x=Rt e^{i\theta}$. Dividing by $R$ gives on each fixed compact interval of $t>0$, uniformly with derivatives,
\[
     t\exp(\cos\theta/(Rt))+
       \frac{R^4}{\beta^4}\,t\,|e^{\beta e^{-i\theta}/(Rt)}-1|^4
               =t+t^{-3}+O(R^{-1}).
\]
The equation $t+t^{-3}=3$ has two distinct simple positive roots. By the implicit function theorem, the true equation has two uniformly separated periodic positive solutions near them for large $R$. They are real analytic functions of $\cos\theta$. Indeed the squared modulus of the exponential difference is analytic in $\cos\theta$ by the even cosine in $\sin\theta$. Rotating the two positive radial graphs gives two strictly nested smooth walls in three dimensions, smooth at both poles. The enclosed materials, each full boundary and each own exterior are connected by the radial descriptions. This verifies geometric legality alone.

## High and intermediate heights

Uniformly as $x\to0$ one has
\[
        |E(x)|\le C\left(|x|^{1/2}
                 +|x|^{1/2-2\beta}|h(x)|^{2\beta}\right).
\]
Consequently $E(x)\to0$ if $|h(x)|$ is bounded, while $E(x)/A(x)\to0$ if $|h(x)|\ge1$. At $|y|\to\infty$ one has $h(y)=y+1+O(1/|y|)$ and $|E(y)|=O(|y|^{-3/2})$. If $|y|\to\infty$ on (1), the preceding escape forces $x\to0$. The possibility $|h(x)|\ge1$ is then excluded by dividing the equation by $A(x)A(y)$. Thus $E(x)=o(1)$, $h(x)h(y)=c^2+o(|y|^{-3/2})$, and
\[
                    y=Y(x)-1+o(1).                                  \tag{2}
\]
Conversely, for $x\to0$ with $|h(x)|\to0$, there is exactly one such marked large root, simple in the projection to $x$. In fact the squared equation in the local square roots, divided by $h(x)$, is $h(y)-Y(x)+o(1)=0$ uniformly on $|y-Y(x)+1|\le1$, by the estimates just used. Rouché's theorem gives the single root and the mark is unique. No root can remain in a compact punctured annulus of $y$ when $x\to0$ and $|h(x)|\to0$ or $\infty$, by (1) and the two estimates for $E(x)$. For $|h(x)|\to\infty$ there is no large root either. On $|x|=1/r$ the largest possible height therefore has size asymptotic to $c^2 r e^r$, using the negative real point for the lower bound. In particular the superpower condition on the maximum height is retained.

## Contact sets and the side probabilities

For $p=1$ or $p=1/2$, take
\[
            \log J(x)=\max\{|\Im Y(x)|,\ |\Im(h(x)^p)|\}
                   \quad (0<|x|\le1/4).
\]
The absolute value is independent of the half-power determination. This is a continuous subharmonic maximum locally, given by log moduli of analytic exponentials of both signs. Normalize the strip height to $n$, in units where $k/2=1$. Define $K_n$ by adjoining 0 to $\{J\ge e^n\}$ and filling bounded complementary components, retaining the exterior containing infinity. The nonzero boundary has $J=e^n$. Each strict superlevel component must accumulate at 0 by the maximum principle and the bounded values on $|x|=1/4$. Every nonzero level point belongs to the closure of the strict superlevel by the nonconstant local harmonic branches. Thus $K_n$ is a full continuum, and $\ell_n=\max_{K_n}|x|\asymp 1/\log n$ by the elementary growth estimates below. In particular $D_n=1+\log(1/\ell_n)=o(\log n)$.

Use harmonic measure from infinity. In $w=1/x$ this is ordinary planar Brownian motion from 0 stopped when it first meets the level in $|w|\ge4$. Filling does not affect the first hit. For $L=\log n$ the two entries before taking the absolute imaginary part become
\[
             c^2 w e^{-w},\qquad e^{p w}/w^p .
\]
Scale $w=Lq$ and use Brownian scaling. On bounded $q$ sets in the closed vertical strip $-1+\epsilon\le\Re q\le 1/p-\epsilon$ neither entry has modulus as large as $n$ for large $n$ on the test range $|w|\ge4$. In a fixed bounded open region with $\Re q<-1-\epsilon$ the first modulus is exponentially larger than $n$ in $L$ and the second is smaller. The corresponding reversed assertion holds in $\Re q>1/p+\epsilon$. Points on the outer sides with large imaginary part of the corresponding entry can be found even with $|\Im w|$ bounded, by varying this coordinate by a fixed sufficiently large interval. These facts also give the preceding estimate for $\ell_n$.

For precision, couple all scaled paths to one planar Brownian motion starting at 0. Up to its first exit from $-1<\Re q<1/p$, every compact initial time interval strictly before the exit avoids the levels for all large $n$. Almost surely, arbitrarily soon after the first sideways exit there is a nondegenerate closed time interval strictly beyond that same side, away from the opposite side. On it the imaginary coordinate has nonzero oscillation. The continuous phase of the relevant entry is $\arg q-L\Im q$ or $p(L\Im q-\arg q)$ there. Its oscillation tends to infinity, so the imaginary part attains the modulus in absolute value at some point on the interval. Thus the first contacts converge in scaled time to strip exit and occur on the corresponding side, since the motion stays a positive distance from the opposite side up to a sufficiently close interval. The time is finite almost surely. The projection to the real axis gives the exit probabilities. In particular
\[
  \Pr\{|\Im Y|=n\}\longrightarrow
        \frac{1/p}{1+1/p}=\frac1{1+p},
  \qquad
  \Pr\{|\Im h^p|=n\}\longrightarrow \frac p{1+p}.                   \tag{3}
\]
The two types cannot occur simultaneously for large $n$ since their modulus requirements are incompatible. The point 0 has harmonic measure zero in the $x$ plane.

On the first type, $|h(x)|\le c^2/n$ and on the second type $|h(x)|\ge n^{1/p}$. All the asymptotics in (2) hold uniformly on the first type. For any fixed $B>0$, there are **no** labels in $B\le |y|\le n/2$ anywhere on the nonzero boundary for all sufficiently large $n$. On the first type there is exactly one $|y|>n/2$ label and $|\Im y|=n+o(1)$. On the second there is none. Thus the expected large count converges to $1/(1+p)$, even though the intermediate-label exceptional set is empty at every nonzero boundary contact. The two types can be separated through ends at 0. This example does not impose any lower bound on the distance of such ends from the puncture.

## Full reciprocal, with no missing constant

The reciprocal argument of NMA26-reciprocal §§1–3 works here without any PDE estimate, as follows. For fixed sufficiently large $n$ the Green function $g_n=g_{K_n}$, extended by zero, satisfies
\[
                 g_n(1/w)\le C_n\exp(-a_n|w|)
                          \quad (|w|\ \text{large}),                \tag{4}
\]
with constants allowed to depend on $n$. In fact for fixed $n$ every disk of a sufficiently large fixed radius $C_n'$ centered at sufficiently large $|w|$ contains a unit-size subdisk, say of radius $1/20$, on which one entry has absolute imaginary part larger than $n$. To see this, at the center at least one of $|c^2 w e^{-w}|,|e^{p w}/w^p|$ is bounded below by a positive absolute constant depending on $c,p$. A bounded horizontal translation in the growing direction makes that modulus greater than $10n$. The translation may depend on $n$ but remains fixed as $|w|\to\infty$. A vertical displacement within a fixed number of periods then attains maximal absolute sine of the phase, and on the small subdisk the same inequality with $n$ holds. The extended Green function is bounded and subharmonic at large $|w|$. Disk area means at each such center therefore reduce its exterior supremum by a fixed factor $1-\delta_n$ relative to the supremum with the radial cutoff decreased by $C_n'$. Iteration proves (4).

For fixed $y$ in any compact punctured annulus, the number of roots in $|w|\le T$ is at most $C(1+T)$ uniformly by Jensen applied to $Q(w,v)^2-c^2wv$, using its value $e^v$ at zero and exponential type there in $w$. Together with (4) this bounds $F_n(y)=\sum g_n(x)$ locally uniformly. For compact $y$ annuli the number of comparison labels at any given $x$ near the contact set is also bounded. If $x\to0$ with comparison labels, $h(x)$ must stay in a compact punctured annulus, and along subsequences $h(x)\to h_*\ne0$, $E(x)\to0$. The squared equation tends normally to $h_*h(y)-c^2$ in the comparison annulus, which is not identically zero. The argument principle on a slightly larger annulus gives a uniform bound. Ordinary compactness suffices for $x$ bounded away from zero.

Thus the truncations $(g_n-\delta)_+$, angular convergence and projection formulas of NMA26-reciprocal apply. Moreover for exterior labels with $|y|\to\infty$, (2) forces $|\Im y|\le n+1$ eventually. Hence $F_n$ vanishes in the fixed far imaginary cones at large radius. The Poisson comparison there removes the possible missing constant in the reciprocal exactly as in that note. In particular for each $B>0$ the full identity is
\[
  \frac1{2\pi}\int_{|y|=B}F_n(y)\,d\arg y
       =\int_{|y|>B}\log (|y|/B)\,d\mu_n(y),
\]
where the left side denotes the normalized angular mean. Its right logarithmic slope in $B$ is minus the expected large count, tending to $-1/(1+p)$. In fact the mean equals $\alpha_n\log n+O_B(1)$, where $\alpha_n$ is the count expectation. Along the approach from infinity $Y$ is holomorphic, starts at zero, and $|\Im Y|\le n$ up to first contact for large $n$. The positive harmonic test $\cosh(\pi\Re Y/(4n))\cos(\pi\Im Y/(4n))$ before that hit gives an exponentially decreasing tail for $|\Re Y|/n$ at the hit by stopping at fixed real levels. This controls the remaining log price by (2).

The model addresses the actual obstruction to the proposed integrality step. A smoothed count with jumps confined to vanishing angular capacity need not be constant on the complementary arcs, even with all projection multiplicities, a single true radial mark per large point, two nested smooth real sections and the full reciprocal identity. The model does not assert holomorphic Helmholtz profiles that induce (1) or this $J$. In particular it does not verify the simultaneous two-end transfer or the sign-resolved physical equations. It cannot decide the equal-far-field question.
