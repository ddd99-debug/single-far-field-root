# NIB29. All inverse labels are small in Green weight, and the angular law separates the actual radial marks

We work on the genuine one-axial-puncture alternative with $K_m$ defined by the **fixed** two-sign test of N187, $1\le|T|\le2$. Coordinates are $x=\Phi_m(z)$, $y=mY$, $s^2=xy$, $g_m(x)=-\log|z|$ on the exterior and zero on the compactum. Use the full reduced symmetric marked incidence of NMA26-reciprocal. Put $d_m=\operatorname{cap}K_m$, $D_m=1+\log(1/\ell_m)$, and
\[
       \epsilon_m=D_m/\log m,\qquad \epsilon_m=o(\alpha_m),
\]
by NMA26-price with $f_m/D_m\to\infty$, $f_m\sim\alpha_m\log m$ of NFA28-gap. Use the levels in NHJ27-lines or any sequence with its tight limiting normalized high law on the two banks. The physical strip is $S=\{|\Im Y|<a_0\}$, $a_0=2/k$, and $G_S(Y,0)=-\log|\tanh(\pi Y/(4a_0))|$ inside $S$, extended by zero on the complement.

The marked lift of the terminal angular measure at $|y|>1$ is
\[
 d\widetilde\gamma_m=\frac{d\theta}{2\pi}
          \sum_{\text{marks over }\Phi_m(e^{i\theta}),\ |y|>1}
                          \delta_{(Y,W)},\qquad
  W=\frac{s}{\sqrt{m d_m}\,B(z)},\qquad B(z)=\sqrt{z\Phi_m(z)/d_m},
                              \quad B(0)=1.
\]
Here $W^2=Y/z$ and $B$ is holomorphic and nonzero throughout the disk. Radial values at the terminal circle are used. The marks are those of the actual incident experiment, including the prescribed conjugate entry throughout. Their normalized high law satisfies the following claim. In every weak subsequential limit of $\widetilde\gamma_m/\alpha_m$,
\[
     z\ \text{has a law }\lambda,\qquad
     Y\ \text{is independent of }z\text{ and has law }\nu=\omega_0^S,
\]
and **given $(z,Y)$ the two values $W=\pm\sqrt{Y/z}$ have equal probabilities**. These are limiting conditional measures, not a pair of labels over a single physical point. Indeed N201 and NDT28-phase typically leave only one high label at a single contact.

There is an inverse form. At an interior $Y\ne0$ give every inverse mark the weight $g_m(x)/\alpha_m$. On any relatively compact $Y$ set off zero the angular measures of these weighted labels have the same limiting law $\lambda$ and the same conditional equal splitting of the radial sign, multiplied by $G_S(Y,0)$. The interpretation is local $L^p(dA_Y)$ convergence for every finite $p$ of each continuous test on the angles and the two marks in a local square-root chart. Individual weights tend to zero uniformly on these sets. No unramified inverse sheet on the punctured strip is assumed.

## 1. A pointwise bound on all labels

Uniformly for $Y$ in each compact subset of $\mathbb C^*$,
\[
   g_m(x)\le m^{-2}
      +\frac{D_m+C}{2\log m-C}
                    \log(1+\Lambda^2/|Y|^2)                         \tag{1}
\]
at every joint label, with $\Lambda$ fixed sufficiently large. This is a fixed-test version of the rational bound in NTH-03. It applies at every large level, before selecting the strip law. Here are the details.

Use $z_m^0=C_*\ell_m$ with $C_*$ large as in NMA26-price. For $|z|\ge z_m^0$ the corresponding $x$ is in a fixed small disk. Up to radius $r_m=e^{-m^{-2}}$ the conformal radial length from $z_m^0$ is $O(1+\ell_m\log m)$ by N183 (4). The two ordered integrations on the scattered profile, as in NMA26-reciprocal §3, give on the path for all $|y|\ge3$ and both radial marks
\[
             |s_\sigma(y,x)|\le C e^{C\sqrt{|y|}}
                         (1+e^m(1+\ell_m\log m)).
\]
Indeed the initial bound is uniform on the fixed punctured starting annulus. The homogeneous evolution to any endpoint costs $\exp(C\sqrt{|y|})$ by separate factorials on the straight $x$ segment and the ordered $t$ paths. Only the source at $t=1$ uses the actual radial path length. At a true root the two exact planes therefore give
\[
                  |\Im y|\le 2m/k+C\sqrt{|y|}+C\log m .
\]
The bound is harmless for smaller $|y|$. In particular $\Re y^2=|y|^2-2(\Im y)^2\ge-C' m^2$ for all these roots without any upper cutoff. Choose $\Lambda^2>2 C'$. Then $Q(y)=y^2/(y^2+\Lambda^2m^2)$ has no pole on the indicated incidence and $|Q|\le1$. The supremum of $\log|Q|$ over all labels at $x$ is subharmonic, by the local power-branch maximum argument using $Q\to0$ at disappearing labels and the uniform upper height bound on compact punctured sets of $x$. At $|z|=z_m^0$ it is bounded by $-2\log m+C$, again by the physical height bound. Interpolate harmonically in the annulus up to $r_m$ and use $|Q|\ge(1+\Lambda^2/|Y|^2)^{-1}$. This proves (1), including $|z|>r_m$ by its trivial depth bound. The omitted $|z|<z_m^0$ has no heights $|y|\gtrsim m$ by escape. In particular $g_m(x)=O_Y(\epsilon_m)=o(\alpha_m)$ uniformly on compact punctured $Y$ sets.

## 2. Exactly harmonic angular tests including half-integer orders

Lift the height plane by $v^2=Y$ and put $\eta=v/W$, so that $\eta^2=z$. Over the exterior define for each nonzero integer $p$
\[
         h_p=\frac{\bar\eta^{-p}-\eta^p}{p},\qquad h_0=g_m(x).
\]
At a lift with $\eta=e^{-g/2+i\vartheta}$, $g=g_m(x)$, we have
\[
         h_p=g\, e^{ip\vartheta}
                  \frac{\sinh(p g/2)}{p g/2}.                         \tag{2}
\]
Each $h_p$ is harmonic on the corresponding normalization off the boundary. Its zero boundary value and inward derivative $e^{ip\vartheta}$ in the Green variable are exact. Define the trace
\[
       T_{m,p}(v)=\frac1{\alpha_m}\sum_{x:\,(x,mv^2)}
                          {\bf1}_{x\notin K_m}\,h_p,
\]
counting all marks with projection multiplicity. In particular $T_{m,0}=F_m(mv^2)/\alpha_m$. On any fixed $v$ disk with closure disjoint from zero the Laplacian of this trace divided by $2\pi$ is the lift, by $Y=v^2$, of the angular high law with weight
\[
        e^{ip\vartheta}=(v/W)^p\quad\text{at }|z|=1.                 \tag{3}
\]
This means one uses a single determination of $v$ over a small disk in $Y$, and repeats on the other disk. There is no additional averaging over the choices of $v$.

To justify the identity first replace $g$ in (2) by $(g-\delta)_+$, with the same phase. This uses a harmonic function on $g>\delta$ since the two powers are simply rescaled by constants. Its Laplacian on the incidence is the indicated angular factor times $|d\arg z|$ on $g=\delta$. Push forward by $v$ locally, as in NMA26-reciprocal. The trace support is locally finite at each positive cutoff, and power charts account for all ramification. For fixed $m,p$ the truncated traces converge in local $L^1$ as $\delta\downarrow0$, dominated on each compact by a constant times the finite Green trace there. The weighted positive-cutoff measures converge by radial continuation to the nonzero terminal points, compact-band multiplicity domination and the argument principle of NMA26-reciprocal §2. The root $B(z)$ also has the required radial limit at each such contact, by continuation of the square root near a nonzero limiting value. This establishes the distribution identity without regularity assumptions on the entire limiting contour.

## 3. Compactness and the puncture

The $p=0$ estimates in NHJ27-lines give a locally uniform bound for $u_m(Y)=F_m(mY)/\alpha_m$ on punctured $Y$ compacts and exponential decay on compact sets outside $\bar S$. They also identify its distributional limit as $G_S(Y,0)$. In detail, the limiting source off zero is $\nu$ there. The nonnegative limit vanishes off $\bar S$, has circular mean $\log(1/r)+O(1)$ near zero, and hence has the sole singular term $\log(1/|Y|)$, as seen by Fourier coefficients bounded by the mean. Subtract the stated $G_S$, which has the same point source and boundary measure by the conformal map $\tanh(\pi Y/(4a_0))$. The difference is harmonic throughout the plane and zero on an open subset. The harmonic-measure density furnished by that map is $1/(4a_0\cosh(\pi t/(2a_0)))$ on each bank, as in NHJ27-lines.

For fixed $p$ the bound (1) and (2) give $|T_{m,p}|\le(1+o(1))u_m(v^2)$ locally off zero. The trace Laplacians have locally bounded total variation there by (3). These facts give local strong compactness in every finite $L^q$. For example on a larger disk use the logarithmic potentials of the source measures, cutting off outside the disk. The logarithmic kernel can be approximated in each finite local $L^q$ by bounded continuous kernels with arbitrarily small norm error uniformly after translation by source points in a compact disk. Weak compactness of the measures therefore gives strong convergence of the potentials on smaller disks. The harmonic remainders are compact by the mean estimates for their derivatives and their bounded $L^1$ norms. Apply this argument also to $u_m(v^2)$.

Every resulting limit $T$ is zero off the lifted closed strip and harmonic off its banks and zero. Its source at the banks is a measure of locally bounded density, since the variation is bounded by the lift of $\nu$. Consequently $T$ is continuous there: the local logarithmic potential of a bounded line density on each regular lifted arc is continuous, by integrability of the logarithmic singularity uniformly on short segments. In the interior off zero, $|T|\le G_S(v^2,0)$ and near zero this bound is $O(1+\log(1/|v|))$. Thus $T$ has at most a logarithmic singularity there. For odd $p$, $T(-v)=-T(v)$ rules out that logarithm. It follows that $T=0$ by the maximum principle applied to each real component on the lifted strip, using the zero boundary values and decay at infinity. For even $p$, subtract a multiple of $G_S(v^2,0)$ chosen to remove the logarithm. The same argument shows that
\[
        T_{m,p}\longrightarrow
             \begin{cases}
               0,&p\text{ odd},\\
               c_p G_S(v^2,0),&p\text{ even}.
             \end{cases}                                             \tag{4}
\]
Here we take any subsequence with limiting marked contact law. For even $p$, (3) identifies $c_p$ as the $p/2$ angular Fourier moment of its first marginal, since each bank sees a multiple of $\nu$. For odd $p$, (3) says that every odd Fourier moment of the lifted angular measure conditional on $Y$ is zero. Taking countably many such tests on a countable family of local $v$ charts gives the simultaneous statement almost everywhere. Even Fourier moments determine the law of $\eta^2=z$ and vanishing odd moments make the conditional law on $\eta$ invariant under $\eta\mapsto-\eta$. This proves the asserted independence and equal splitting for the terminal law. For the inverse law use (2) to remove the hyperbolic sine factor uniformly for each fixed $p$ and approximate continuous angular functions by trigonometric polynomials. The strong compactness just proved and uniqueness of every subsequential limit give the stated inverse conclusion.

## 4. A range of varying angular orders

The same argument allows an integer order $p=p_m$ of fixed parity under
\[
         \begin{cases}
          |p|\,\epsilon_m\le 1-\varepsilon,&p\text{ odd},\\
          |p|\,\epsilon_m\le 2-\varepsilon,&p\text{ even}
         \end{cases}
\]
for fixed $\varepsilon>0$. In (4) retain the factor $\sinh(p g/2)/(p g/2)$ for the inverse test. For even orders take subsequences along which the $p/2$ angular moments have a limit. For odd orders the source (3) tends weakly to zero on all compact windows of both banks. Indeed compactness and boundary control work unchanged. By (1), near $v=0$ the limiting bound for $|T|$ is at most
\[
   C_\varepsilon(1+\log(1/|v|))
     \begin{cases}
        |v|^{-1+\varepsilon},&p\text{ odd},\\
        |v|^{-2+\varepsilon},&p\text{ even}.
     \end{cases}
\]
Here first take the limit at each fixed nonzero $v$ and use
$\tfrac12\log(1+\Lambda^2/|Y|^2)\le C+2\log(1/|v|)$ near zero. Negative radial powers in a harmonic expansion are excluded for odd orders and only the first negative power could remain for even orders. That one is odd and so absent. Thus the same proof works. For $p\,\epsilon_m=o(1)$ the factor in (2) can again be discarded in the interior.

These assertions constrain the actual marked projection. The two plane signs control (1) and the vanishing outside the strip. Neither a mixed illumination nor an abstract projection may simply be substituted for them. The weak marked split does not produce simultaneous high neighbors over the same base point. The inverse individual Green costs all vanish compared with their sum, so minimality of the limiting Green function alone does not supply an inverse sheet of nonzero normalized mass.
