# NPR47-08. Fixed relative univalence forces positive price, and marked-start paths admit subpower inverse disks

Use the actual finite expanding collar of N371 and any directed joint step $X\mapsto Y$. Write $z,w$ for logarithmic angular variables with imaginary parts $r=-\log |X|$, $S=-\log |Y|$. On the **actual germ** put
\[
          J=dw/dz,\qquad \rho=|J|r/S,\qquad D=-\log\rho .
\]
On almost every projected terminal path with $S/r\to\infty$, for every fixed $\delta>0$ there are arbitrarily late points where the forward graph is not univalent on the input disk $|z-z_0|<\delta r$. This part does not require that a mark be reachable.

Put $N=\log(1/S)$ and $E(N)=\sqrt{N\log\log(N+10)}\log(N+10)(\log\log(N+10))^{1+\epsilon}$, $\epsilon>0$. On **every** step reachable by a finite directed path from a mark, under the hypotheses of NPR47-07, there is at each sufficiently late point a genuine single-valued inverse taking the current value and defined on an output disk of radius at least
\[
                 S\exp[-C E(N)\log(N+10)
                                  (\log\log(N+10))^{1+\epsilon}].    \tag{1}
\]
In the incoming clock $dT=r^{-2}dt_z$ (each real coordinate of the projected motion has bracket $dt_z$) one has
\[
                    \int^T(1-\rho^2)_+\,dt=O(E(N)).                 \tag{2}
\]
Outside a set of clock density zero the normalized graphs are asymptotically hyperbolic isometries on every fixed relative neighborhood. The exceptional scales have not been excluded for all sufficiently late times.

## 1. Separate local branches and an upper bound on the metric derivative

The terminal disk images at one input are distinct a.s. Indeed N285 gives distinct physical limits, and a common terminal disk angle would give a common physical value by the projected disk Brownian law for the bounded inverse chart on an outer annulus. Use also the cone bounds in N365. Interior disk images are nonzero and distinguish ordinary arguments. The bounded monic coefficients of the active disk roots have almost sure terminal limits by the bounded annular harmonic representation on the input disk path. For all sufficiently late centers there are therefore separated analytic elements on a disk of radius a fixed small multiple of $r$, by Cauchy and the terminal separation.

In fact on every fixed compact set in the rescaled input half-plane (sending the current center to $i$), these coefficients converge uniformly to their constant terminal values. For the first small relative disk this follows from the intrinsic superlevel argument of NPR47-03 §1: any fixed variation has a fixed chance of being observed in the remaining projected disk motion, contradicting the convergence on the path. Apply the argument to the variation from the current center, with rational scales of error and deterministic starts for the remaining oscillation. The extension to every fixed compact set follows by normality and the identity theorem for the limiting coefficients. This proves the assertion about separated elements without assuming a global collar free of ramification.

At an ordinary center apply Schwarz–Pick to the bounded holomorphic annulus function
\[
            B(Z)=\prod_j\frac{Y_j(Z)-Y(X)}
                                      {1-\overline{Y(X)}Y_j(Z)} .
\]
In the covering strip $0<\Im z<\delta_0$ the source density is $(\pi/\delta_0)\csc(\pi r/\delta_0)$. The target disk density for the selected factor in the $w$ coordinate is $1/\sinh S$. The product of the other factors at the center is of modulus at least $1-CS$ by separation, because $1-|B_j|^2=(1-|Y|^2)(1-|Y_j|^2)/|1-\bar Y Y_j|^2$. Since $B(X)=0$, this gives
\[
                    \rho\le1+C(S+r^2)\le1+C'S.                    \tag{3}
\]
On the fixed small relative input disk this holds with $S$ replaced by the center's height times a constant, by separation and Harnack for the positive output height. All constants may be chosen on countably many terminal subclasses.

## 2. The obstruction to relative univalence

The outgoing half-plane clock has increment $dT'=\rho^2\,dT$. Both clocks diverge at the joint end. In their own clocks $\log r,\log S$ are real Brownian motions with drift $-1/2$, up to initial values, so neither can tend to negative infinity at finite clock. Thus $\log(1/r)\sim T/2$ and $N\sim T'/2$. We have
\[
                  \int_{\rho\ge1/2} S\,dT\le4\int S\,dT'<\infty .
\]
The negative part of $1-\rho^2$ is integrable in $dT$ by (3). The drift of $\log(S/r)$ is $(1-\rho^2)dT/2$ and its real martingale part has bracket at most $(1+\rho)^2dT$. Therefore if $A=\int(1-\rho^2)_+dT$ remains finite the ratio cannot tend to infinity. Indeed the martingale either has a finite limit or has arbitrarily negative excursions by Brownian time change. All clock statements here are pathwise almost-sure implications on ordinary restarted lifts, not calculations of drift under conditioning on a terminal angle.

Suppose now every sufficiently late incoming disk of some fixed relative size is univalent for the forward graph. Shrink these disks by fixed factors when necessary. Then $D$ is smooth on them and
\[
              \Delta_{\rm hyp}D=1-\rho^2,\qquad
     |\nabla_{\rm hyp}D|^2\le C\big((1-\rho^2)_++S\big)              \tag{4}
\]
at the centers, with the half-plane metric. The equation follows since $\log|J|$ is harmonic on an univalent disk. For $\rho\le1/2$ a bounded center gradient follows by Koebe for the logarithmic derivative of the univalent element, the gradient of $\log r$, and (3) for $\log S$. If $\rho\ge1/2$ at the center, put $v=D+C_0S_{\rm center}$ on the disk. By (3) take $C_0$ large enough that $v\ge S_{\rm center}$. Since $D$ is bounded below there and $|1-e^{-2D}|\le C|D|$ for such $D$, we have $|\Delta_{\rm hyp}v|\le C v$. On the fixed rescaled smaller disk the Harnack inequality for a positive solution with bounded zeroth-order coefficient and the interior gradient estimate give $|\nabla_{\rm hyp}v|\le Cv$ at the center. Since $v$ there is bounded by $C((1-\rho^2)_++S_{\rm center})$, this proves (4).

If $A$ diverges, the local martingale part of $D$ has bracket $O(1+A)$ by (4), since on $\rho<1/2$ the integral of $S$ costs at most a constant multiple of $A$. Its drift is $\tfrac12 A+O(1)$, so $D\sim A/2$ a.s. This forces $\rho\to0$, then $A\sim T$, and finally $\int\rho^2dT<\infty$, contrary to outgoing circle death. The claimed univalence obstruction follows. The equation in (4) was used only on genuine univalent neighborhoods. It would be invalid across a critical point of the forward graph.

## 3. Actual inverse disks on a marked-start path

NPR47-07 gives $\log(S/r)=O(E(N))$, so $T\sim T'\sim2N$. The log-ratio martingale in §2 is $O(\sqrt{T\log\log(T+10)})$ a.s. by (3), its bracket estimate and the dyadic exponential test of NPR47-02. This proves (2).

By (3), $\log^+|J|\le C E(N)$. Use the logarithmic two-level proof of NPR47-03 §2 with upper bound $C E(2^{j+2})$ and lower magnitude $C'E(2^{j+2})(j+2)\log^{1+\epsilon}(j+2)$ on the dyadic $N$ range $[2^j,2^{j+1}]$. Thus
\[
           |\log|J||\le C E(N)\log(N+10)(\log\log(N+10))^{1+\epsilon}
\]
at all sufficiently late points. This step uses the **forward** analytic derivative on the separated portion of the normalized germ. Stop at loss of separation and ordinary chart failures, after countable restarts. Its zeros are isolated and polar on the actual motion. No reciprocal derivative has been extended across possible critical values, and no estimate of the inverse derivative on a full test region has been assumed. The same displayed bound follows for $|\log\rho|$ by NPR47-07.

On the fixed small relative input disk positivity and Harnack for $\Im w$, then interior differentiation, give $|w''|\le C S/r^2$ on the central half. In a disk of radius $c\rho r$ the derivative thus varies by less than half its central modulus with fixed small $c$. Integration on segments gives univalence there, and Rouché gives an output disk of radius $c'\rho^2 S$. This proves (1).

Finally, (2) and $E(N)=o(N)$ give $\rho\to1$ outside a set of clock density zero by a slow diagonal choice of thresholds and (3). On these times the graph is available on every fixed hyperbolic input disk by §1. In any normal limit the half-plane map fixes the normalized center with derivative modulus one, hence is an automorphism. The corresponding inverse elements exist on every fixed hyperbolic disk after taking a slightly larger compact input disk and using Rouché. No conclusion at the remaining recurrent exceptional scales follows. In particular (1) is not a replacement for the fixed size premise of §2.
