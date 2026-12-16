# N171. At most one large height in the whole normal window

Use the physical axial puncture setting of N169, its normal scale $s$, first heights $a_j$, and the **same** near-maximal fiber $b_0$. Assume (C) there for both signs. In particular it suffices to have the disk null-series bound $L(1/|b_0|)=O(s)$. Write $b=b(u)=b_0\exp(-u/\beta)$. For every fixed $D$ and fixed $0<\alpha<1$, over every point of $|u|\le D$ there is **exactly one** joint first height with $|a|\ge s^\alpha$ for all sufficiently large scales, counted with its radial determination and local projection multiplicity. This applies to a union of components, using its own normal maximum in N169. It does not prove there are two such heights from two physical walls.

The proof needs two regions of large growth on the same scaled plane, for opposite plane exponents. In those regions a change of coordinates makes a symmetric second moment constant to relative $O(s^{-2})$. At order $1/s$ the changes of coordinates have opposite signs. All calculations below concern the real sound-soft experiment of R2243 and its continued conjugate, without additional illumination.

## 1. The high divisor and two regions of growth

By N169 §5 the heights $|a|>s^{1/2}$ constitute a finite analytic divisor of degree $d=d_s$ over disks of radii tending to infinity sufficiently slowly. Multiplicity refers to the reduced curve normalization. Denote their mean by $A$. After taking a subsequence assume $\gamma\to\gamma_*$, $|\gamma_*|=1$. Uniformly on compact sets,
\[
       \frac{a_j}{s}=\gamma_*e^u+o(1),\qquad
       \frac{A'}s=\gamma_*e^u+o(1).
\]
Here primes refer to $u$. Suppose along a subsequence $d\ge2$.

For either sign set $h=\sigma ik/2$, $V(t,b)=h^2+1/(4(t-b)^2)$ and
\[
 P(t,u)=\sqrt{t-b}\exp(h(t+b)),\quad
 G(t,u)=\sqrt{t-b}\,s_\sigma(t,b),\quad H=G_t,\quad m(u)=\Re(hA(u)).
\]
The double cover in $t$ includes both determinations; retain the matching square root in the plane. On it
\[
             \partial_u H=V(t,b)b'G,\qquad G(a_j,u)=-P(a_j,u)          \tag{1}
\]
on the actual marks. Choose $\theta_h\in[-\pi,\pi]$ with $h\gamma_* e^{i\theta_h}=k/2$. Take $x_0$ sufficiently large, independent of $s$, then $\eta>0$ small. Use the rectangle
\[
       x_0\le\Re u\le x_0+2,\qquad |\Im u-\theta_h|\le\eta .
\]
There $\partial_x m\ge c s$ for fixed $c>0$, $x=\Re u$. By N169 (4) the initial supremum of $|H|$ on any fixed annulus $c_1s\le|t|\le C_1s$, including both determinations, at $x=x_0$ has logarithm bounded by
\[
  s\max\left(C_0,\tfrac k2\exp\sqrt{x_0^2+(\pi+\eta)^2}\right)+o(s).
\]
Use the norm on a larger cone and the interior mean inequality. We may take the larger of the two constants $C_0$. For $x_0$ large the displayed bound is at most $m(x_0+1+i y)-c_*s$ uniformly in the indicated $y$ interval, for some $c_*>0$, for both signs. Take the annulus with enough room on both sides for all the heights in either rectangle, and choose local marks continuously there.

Here and below all constants may depend on these fixed rectangles and the annulus. Put $\delta_s=\sup |b'|$ on the rectangles, so $\delta_s\to0$. On the whole double annulus at any one $u$ the supremum $M$ of $|H|$ controls the oscillation of $G$ by $C s M$, using paths of length at most $Cs$ and the chosen square root on the double annulus. Some root satisfies $\Re(h a_j)\le m(u)$ because $A$ is the mean. Therefore
\[
      \sup |G|\le C\sqrt{s}\exp m(u)+CsM .
\]
Integrate (1) along each horizontal segment. Gronwall gives
\[
 M(x)\le M(x_0)e^{C\delta_s s(x-x_0)}
   +C\delta_s\sqrt{s}\int_{x_0}^x
          e^{C\delta_s s(x-v)}\exp m(v+i y)\,dv.
\]
Consequently on $x_0+1\le x\le x_0+2$,
\[
       M\le C(\delta_s+e^{-c' s})s^{-1}\sqrt{s}\exp m(u),\qquad
       |G|\asymp\sqrt{s}\exp m(u) .                                  \tag{2}
\]
The lower bound uses a root with $\Re(h a_j)\ge m$ and the same oscillation estimate. The constants are independent of $d$. No selection of a globally analytic maximizing root has occurred.

## 2. A more accurate estimate from the mixed equation

Work on an open disk inside this last rectangle, shrinking it a fixed amount whenever needed. Use a fixed ordinary $t$-disk of radius $c_2s$ inside the annulus containing all the high roots over this disk in $u$, with ample margin. This is possible by first fixing a center, then using the convergence $a_j/s\to\gamma_*e^u$ and taking the $u$-disk small. Choose one determination of the radial square root on the $t$-disk and one square root of $t-b$ there. In the rest of this section $G,P$ use these choices. For the other radial determination use the same weight, so the two weighted scattered terms sum to a term $E$ satisfying
\[
                       |E|\le \exp(o(s)).
\]
Indeed the unweighted sum is the regular sine-kernel part in the physical sphere representation as in NTD-decay §2. For a fixed real source point the squared range is $tb$ plus terms linear in the complex coordinates and bounded terms, hence $O(s)$ on the disk. The entire sine kernel and its source derivatives cost at most a polynomial times $\exp(C\sqrt{s})$ there, also across a vanishing range. This representation holds initially on the sphere exterior, where reversing the radial mark reverses the outgoing range in the fundamental solution, and then on the paired continuations by analytic identity. Multiplying by $\sqrt{t-b}$ changes only a polynomial. Derivatives on smaller disks have the same bound. This also follows by summing the opposite radial Taylor tails in the exact spherical expansion. The estimate is used only where the growing entry is exponentially large.

By (2), $P_t=(h+1/(2(t-b)))P$ dominates the corresponding scattered derivative at each root. The joint divisor therefore consists there of simple graphs over $u$, by the implicit function theorem on the growing entry, and two different determinations cannot have the same height because $E$ is small. The finite unramified covering on the disk splits into labeled graphs. All estimates below are uniform in the labels. With the reference determination one has
\[
             G(a_j,u)=\pm P(a_j,u)(1+O(e^{-c s}))
\]
with fixed signs on the disk. The relative errors are holomorphic there and have exponentially small derivatives on smaller disks. The fixed square root of $t-b$ on the reference disk may differ by a sign from that used on the double annulus; (2) applies in modulus.

Set $L=G_t/G$. By (2) this is holomorphic and $O(1/s)$ on the product of disks. For $\Delta_{ij}=a_i-a_j$ the ratio of the two equations gives
\[
 h\Delta_{ij}+\tfrac12\log\frac{a_i-b}{a_j-b}
             -\int_{a_j}^{a_i}L(t,u)\,dt
                         =i\pi n_{ij}+O(e^{-c s}) .                   \tag{3}
\]
The logarithm is the difference of one branch in the common disk, the integral uses the straight segment, and $n_{ij}$ is a fixed integer, with parity determined by the relative sign. When the two roots are on the reference mark the error may be taken zero. For two on the other mark one can likewise use its own logarithmic derivative to have zero error. In particular for distinct labels $n_{ij}\ne0$. For equal signs this follows from (3) with the corresponding exact derivative, since the logarithm and integral are $O(|\Delta_{ij}|/s)$. The exact and approximate integers agree, since the two logarithmic derivatives differ by an exponentially small amount by the bound on $E$. Opposite signs already give odd integers. Hence
\[
  |\Delta_{ij}|\asymp |n_{ij}|,\qquad
  \Delta_{ij}=i\pi n_{ij}/h+O(|n_{ij}|/s),\qquad
  |\Delta'_{ij}|\le C |n_{ij}|/s .
\]
The last estimate follows on a smaller disk by Cauchy. In particular $a_j'=A'+O(1)$, since $|n_{ij}|=O(s)$ for every pair.

Write $D_G=G_u/G$, with the partial derivative at fixed $t$. Differentiating the actual root identities gives
\[
 D_G(a_j,u)=h(a_j'+b')+\frac{a_j'-b'}{2(a_j-b)}
                         -L(a_j,u)a_j'+O(e^{-c s})
                =h A'+O(1).
\]
Moreover $(D_G)_t=L_u=O(1/s)$ by the Cauchy inequality in $u$ on a smaller disk. Integration through the common $t$-disk gives $D_G=hA'+O(1)$ throughout. Now the weighted PDE in (1) yields
\[
 Vb'=L_u+LD_G,\qquad
                  L(t,u)=\frac{h b'}{A'}+O(s^{-2}).                   \tag{4}
\]
Here $V=h^2+O(s^{-2})$, $|A'|\gtrsim s$, and the error is uniform. In particular discarding the motion of $b$ at the earlier step would not justify this order of error.

## 3. Comparing the same symmetric moments on both disks

For either $h$ define on every fixed scaled disk, once $s$ is large,
\[
 T_h(a,u)=\left(1-\frac{b'}{A'}\right)a+
                     \frac1{2h}\log\frac{a-b}{A-b},\qquad
 J_h(u)=\frac1{d^2}\sum_{i,j}
                   (T_h(a_i,u)-T_h(a_j,u))^2 .                        \tag{5}
\]
The logarithm uses the neighborhood of 1, by uniform near-maximality of the whole high divisor. The symmetric sum is holomorphic across projection branch points by the local finite normalization, and is $O_D(s^2)$ on every fixed disk $|u|\le D$. These statements hold *for both signs* with the very same $A$ and all the same heights.

On the final smaller disk in §2 for this sign, (3),(4) show that
\[
 J_h(u)=C_h(1+O(s^{-2})),\qquad
                  C_h=\frac1{d^2}\sum_{i,j}(i\pi n_{ij}/h)^2 .
\]
Indeed the error on each difference is $O(|n_{ij}|/s^2)$ when $i\ne j$. Each leading square is real and strictly positive for $i\ne j$, so $C_h$ is bounded below by a fixed positive constant, even if $d$ varies. The same integrals give $C_h=O(s^2)$. Use the three-circle inequality for $J_h/C_h-1$ around the center of this disk. On an arbitrarily large fixed concentric circle the bound is $O_D(s^2)$, whereas on a fixed small circle it is $O(s^{-2})$. To reach any chosen fixed compact set take the outer radius so large that the interpolation weight of the outer circle is below $1/8$. This gives
\[
                  J_h=C_h(1+O(s^{-3/2}))
\]
throughout the compact set. The domains of definition needed here exist by N169 §5. Apply this separately to the other sign.

For $h=ik/2$ compare (5) for $h,-h$ on its own growing disk. Put $B=1-b'/A'=1+o(1)$. Uniformly for all pairs there,
\[
 T_{\pm h}(a_i,u)-T_{\pm h}(a_j,u)
       =\Delta_{ij}\left(B\ \pm\ \frac1{2h(A-b)}+o(s^{-1})\right).
\]
This uses the uniform $o(s)$ deviations from $A$ and the integral of $1/(t-b)$ along the segment. By (3) the sum of $|\Delta_{ij}|^2$ is comparable to the modulus of the sum of $\Delta_{ij}^2$, since they have a common leading real direction there. Thus
\[
       s\left(\frac{J_h}{J_{-h}}-1\right)
              =\frac{2s}{h B(A-b)}+o(1)
                \longrightarrow \frac{2}{h\gamma_*e^u}.
\]
Yet the left side equals the constant $s(C_h/C_{-h}-1)$ up to $o(1)$ on that disk, since the ratio tends to 1. The nonconstant limit gives the contradiction. This proves $d=1$. The other fixed cutoffs $s^\alpha$ give the same statement by (5) of N169.

The logarithmic correction in (5) comes from the three-dimensional radial weight. The proof uses the full moving memory term in (4), the two actual signs of the unmodified plane and the small entire sum of the opposite *scattered* marks. The initial estimate and the differentiation of the growing zero would both require new terms for mixed incidence. Nothing here rules out a single high root over every such disk, different maxima for different components, or larger-than-controlled initial profile cost. The general nested problem remains open.
