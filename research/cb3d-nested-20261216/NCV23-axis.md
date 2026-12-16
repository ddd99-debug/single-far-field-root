# NCV23. What the single high root forces at the complex axis

This note is restricted to the physical one-axial-puncture alternative of R2243, NRS-9. Use the actual two determinations of the scattered field and the two signs from the original plane and conjugation. Let the reduced joint divisor be the same one throughout. Take a sequence of N169–171 windows with the stronger start control
\[
 l=|b_0|\to0,\qquad L(1/l)=O(s),\qquad \log \beta=o(\log s).
\]
In this setting also $\log(1/l)=o(\log s)$ by unbounded limiting slope. The estimates below are **conditional on these start controls**. The N169–171 hypotheses on the normal scales, the near-maximum root and compact disks are retained. Write $b=b(u)=b_0 e^{-u/\beta}$, $\delta=l/\beta$, $A=A_s(u)$ for the unique high height. After a subsequence $A/s\to\gamma e^u$ with derivatives on compact sets. The parameter $u$ is the scaled variable, and a prime differentiates in $u$.

1. On the final growing rectangles of N171, taken sufficiently far to the right and slightly shrunk, every other joint height $a'$ satisfies
\[
                            |a'| < l(1+1/(3\beta)).
\]
This sharpens the subpower cutoff there. Both radial determinations are included.
2. Suppose a low height $a_2(u)$ is holomorphic over disks of radii tending to infinity in the scaled $u$-plane, with a joint mark in every fiber. One may also take any holomorphic joint graph distinct from the high one. On a smaller compact subdisk of either growing rectangle,
\[
               \inf \frac{|a_2(u)-b(u)|}{\delta/s}\longrightarrow\infty .
\]
This is a restriction at the scale of the very first complex-axis zeros, and uses both signs and the three-dimensional axis condition. It does **not** imply that such a low graph exists, or that every root of small modulus is in this near-axis range.

## 1. Uniform control inward to a moving small radius

Use $h=\sigma i k/2$, $P(t,u)=\sqrt{t-b}\exp(h(t+b))$, $G=\sqrt{t-b}\,s_\sigma(t,b)$, $H=G_t$, $V=h^2+1/(4(t-b)^2)$. The variable $t$ denotes first height, and $s_\sigma$ is the actual scattered wave. We have $H_u=b'VG$, and at $A$ on its actual mark, $G=-P$. Fix $y=\Im u$ close to $\theta_h$ with $h\gamma e^{i\theta_h}=k/2$. Take $0\le x=\Re u\le x_0+3$, with $x_0$ a large constant. Thus for $m=\Re\Phi_h$, $\Phi_h=h(A+b)$, we have $m_x\ge cs$ and $m(x_0+iy)$ exceeds the initial logarithmic cost by a fixed positive multiple of $s$ when $x_0$ is sufficiently large.

Use the two-turn annulus
\[
         l(1+1/(3\beta))\le |t|\le C s,\qquad
         w(t)=1+(|t|-l)^{-2},\qquad
         M=\sup |H|/w.
\]
The outer constant may be arbitrarily large and fixed, and is taken with room for $A$ and the radial marks. At $x=0$ the N2–N5 spherical series of R2243 gives $M\le\exp(C_0s+o(s))$ with $C_0$ independent of the fixed outer constant. In fact $|1/t|\le 1/l$ and $|1/b|=1/l$. In the notation of NDS-02, $K_n(Y/X)$ costs a bounded power of $\beta$ uniformly, by the geometric factor $(1+c/\beta)^{-j}$ in its sum. More precisely $C_{n-j}/C_n\le C\sqrt{j+1}$, by $(n+1)/(n-j+1)\le j+1$. Cauchy–Schwarz on the null coefficients at radius $1/l$ alone does not sum the undamped leading endpoint. Instead apply the disk supremum multiplier estimates of N119 or the following elementary version. For $j\ge1$ the multiplier $\mathbf 1_{n\ge j} C_{n-j}/C_n$ is decreasing to 1 on that tail and differs from 1 by $O(j/n)$ for $n\ge2j$. Hence its difference from 1 has $\ell^2$ norm $O(j+1)$, enough by Cauchy–Schwarz. For the radial multiplier $Z_n(q)$ one has $|Z_n-1|\le C(1+|q|)^2 e^{2|q|}/n$ for $n\ge1$ by the product estimate in NEG-01, summing the Taylor terms without truncating the exponential majorant. Here $|q|\le C'\sqrt{sl}$, and $n=0$ is bounded by $\exp(O(|q|))$. The $j$-sum has polynomial cost in $\beta$. The bound on $H$ follows by Cauchy after changing $1/(3\beta)$ to $1/(4\beta)$ in the auxiliary annulus. Square roots, radial denominators and the Cauchy loss cost $\exp(o(s))$. The reflected series has the same disk maximum.

Paths joining any two points of this annulus on the double turn can use radial segments and a circle in the outer range. Consequently $\int w\,|dt|\le C_1(s+\delta^{-1})$ along each such path. By the root equation and $|V|\lesssim w$,
\[
 \sup |G|\le C_2\sqrt{s}\exp m+C_2(s+\delta^{-1})M,\qquad
 M(x)\le M(0)+C_3\delta\int_0^x \big(\sqrt{s}\exp m+(s+\delta^{-1})M\big)\,dx .
\]
Here and below the constants can depend on the fixed rectangle and annulus. The exponential cost rate $O(1+\delta s)=o(s)$ is absorbed by $m_x$. Hence in $x_0+1<x<x_0+2$,
\[
  M\le C_4\delta s^{-1}\sqrt{s}\exp m,\qquad
  \operatorname{osc}G\le C_5(\delta+s^{-1})\sqrt{s}\exp m,\qquad
  |G|\asymp\sqrt{s}\exp m .
\]
Oscillation uses a coherent lift of the square root and radial mark on the two-turn annulus. The lower bound follows at once from $G(A)=-P(A)$. At any other root in the annulus we would have $|P|\gtrsim\sqrt{s}\exp m$, forcing $|t|\gtrsim s$ since $m\gtrsim s$. This is impossible by N171. The cutoffs in the statement now follow, including for $|t|>Cs$ by the common height maximum.

## 2. The relative precision needed at a fixed first height

On a fixed smaller $u$-disk use the lift of $G$ coming from the high root. Write $L_t^*=G_t/G$, $D=G_u/G$ with the partial at fixed $t$. The above bounds give
\[
 |L_t^*|+|\partial_u L_t^*|\lesssim \delta w(t)/s,\qquad
 D(A)=\Phi_h'+O(1),\qquad D(t)=\Phi_h'+O(1).
\]
The derivative estimate uses Cauchy on a slightly larger $u$-disk. The value at $A$ follows by differentiating $G(A)=-P(A)$ and subtracting $L_A^* A'$. The last estimate integrates $\partial_t D=\partial_u L_t^*$ on the paths above. Then
\[
       L_t^*=\frac{h b'}{A'}+
          O\left(\frac{\delta}{s}|t-b|^{-2}
                       +\frac{\delta w(t)}{s^2}\right)
\]
by $\partial_u L_t^*+D L_t^*=b'V$. The integrated error is $O(1/s)$ along the same paths, using $\int |t-b|^{-2}|dt|=O(\delta^{-1})$ for those radial and outer circular paths. Fix $t_0=b(-1+i\theta_h)$, so $|t_0|=le^{1/\beta}$. Then
\[
 G(t_0,u)=-\sqrt{A-b}\exp(\Phi_h-h A b'/A')\,(1+O(s^{-1})).       \tag{1}
\]
Indeed $h t_0 b'/A'=O(1/s)$. The correction $-h A b'/A'$ in the exponent need not be $O(1/s)$ and has been kept. This estimate is holomorphic locally in $u$ on a fixed small disk, after making the choices of determinations.

Let $U(t,b)$ be the unweighted total entry on the determination reached at $t_0$, so $U=\exp(h(t+b))+G/\sqrt{t-b}$. For $t_0$ and $b$ small and close relative to $l$ there are two regular local determinations through $t=b$. The other radial mark has the negative of the same leading term for the scattered part, up to a bounded unweighted term. Indeed the unweighted sum of the two scattered marks is entire, by the sine-kernel argument of N171. Both planes here are bounded. Thus either local total determination obeys
\[
 U(t_0,b)=c_h\sqrt{(A-b)/(t_0-b)}\,
       \exp(\Phi_h-h A b'/A')\,(1+O(s^{-1})),                    \tag{2}
\]
where $|c_h|=1$ and the square roots can be chosen consistently on the disk.

## 3. Recovering the true diagonal traces

For each of the two local radial marks put $F(\xi)=U(\xi,\xi)$. The axial regularity of the unweighted three-dimensional wave gives, with the corresponding choice of sign on the segment,
\[
 U(t,b)=\frac1\pi\int_t^b
  \frac{F(\xi)\cosh(k\sqrt{(\xi-t)(b-\xi)})}
       {\sqrt{(\xi-t)(b-\xi)}}\,d\xi .                             \tag{3}
\]
Start with the straight segment and the square root giving unit average for constant numerator. One proof is to verify the formula on $\exp(i\lambda \xi)$ by the substitution $\xi=(t+b)/2+(b-t)\cos\theta/2$. Averaging the exponential after separating the two terms of the hyperbolic cosine gives
$\exp(i\lambda(t+b)/2) I_0((b-t)\sqrt{k^2-\lambda^2}/2)$, exactly the regular axisymmetric solution with that axis trace. Differentiating at $\lambda=0$ gives polynomials. Holomorphic traces on a disk then follow by uniform Taylor approximation on smaller disks. The regular even axis series is unique by recursion in the radial powers in the three-dimensional equation. Here all short segments are in a disk of radius $C\delta$ about $t_0$ avoiding zero, so both radial determinations have this regularity by the puncture series or by continuation of the axis-regular cosine and entire sine parts.

Set $x=b-t_0$ temporarily, and
\[
   R(x)=\int_0^x\frac{U(t_0,t_0+y)}{\sqrt{x-y}}\,dy,\qquad
   f(v)=F(t_0+v)/\sqrt v .
\]
Substitution of (3) and the beta integral give
\[
 R(x)=\int_0^x f(v)J(v,x)\,dv,\qquad
 J(v,x)=\sum_{j\ge0}\frac{C_j k^{2j} v^j(x-v)^j}{(2j)!},
 \quad C_j=4^{-j}\binom{2j}{j}.
\]
In particular $J(x,x)=1$. Differentiating gives an equation of the second kind with kernel $J_x=O(\delta)$ on the small disk. Its Volterra resolvent gives
\[
 f(x)=R'(x)+\int_0^x K(v,x)R'(v)\,dv,\qquad
              K=O(\delta),\quad K_v=O(1).
\]
The bounds follow by the convergent iterated integrals, then Cauchy on a slightly larger fixed multiple of the small disk. The square-root singularity at zero is integrable. Integrating by parts, the error from replacing $f$ by $R'$ is $O(\delta\sup|R|)$ along any of the paths of length $O(\delta)$ used below.

To compute $R$ for the $u$-disk in (2), continue the integration path from $t_0$ to $b(0+iy)$ in $|1/\xi|\le 1/l$, then along $\xi=b(w+iy)$, $0\le w\le\Re u$, with $y=\Im u$. One can first change angle on the outer circle, then move radially. Square roots are continued from the straight segments; the angular aperture about $\theta_h$ can be fixed sufficiently small that these deformations have no extra turns about the final point. Initial costs along the first part are $\exp(C_0s+o(s))$ by the same disk bounds as above. On the radial part the Gronwall estimate of §1, prior to discarding the initial term, bounds $|U(t_0,\xi)|$ by
\[
       e^{C_0s+o(s)}
          + C\sqrt{s/\delta}\exp(\Re\Phi_h(w+iy)).
\]
Here $|t_0-\xi|\gtrsim\delta$ on that part. These bounds show that the integral a fixed positive $w$-distance before the endpoint is exponentially negligible relative to the final term, on a fixed smaller disk of (2).

At the endpoint, the leading asymptotic is
\[
 R(b-t_0)=U(t_0,b)
       \sqrt{\pi b'/\Phi_h'}\,(1+O(s^{-1})).                       \tag{4}
\]
For detail put $w=\Re u-\tau$, $\tau\ge0$. The differential divided by the square root in the integral contributes $\sqrt{b'}\,\tau^{-1/2}(1+O(\tau))$ with consistent orientation. The amplitude in (2) after removing $\exp\Phi_h$ has logarithmic derivative $O(1)$ on the disk by Cauchy and the explicit formula. The exponential quotient is $\exp(-\tau\Phi_h'+O(s\tau^2))$. Since $\Re\Phi_h'\ge cs$, integration against $\tau^{-1/2}$ gives the gamma integral in (4), with relative error $O(1/s)$ by integrating $C(\tau+s\tau^2)\exp(-cs\tau/2)$ on a small fixed interval. The same reasoning near every final point and the earlier exponential bounds show $\sup|R|\lesssim |R(b-t_0)|$ on this integration path. The bounds for the earlier part also follow directly by integrating the inverse square root along the initial arc and radial segment, each of length $O(\delta)$. The quantities in (4) are holomorphic on a fixed disk, so the relative error has derivative $O(s^{-1})$ on a smaller disk. Consequently $R'(b-t_0)=(\Phi_h'/b')R(b-t_0)(1+O(s^{-1}))$. The resolvent error is $O(\delta^2/s)$ relative to this.

Substitution into $F(b)=\sqrt{b-t_0} f(b-t_0)$ yields, on either local mark,
\[
   F(b(u))=\kappa_h D_h(u)\exp(\Phi_h(u))(1+O(s^{-1})),\qquad
   D_h=\sqrt{(A-b)\Phi_h'/b'}\exp(-h A b'/A'),                    \tag{5}
\]
where $\kappa_h$ is a nonzero constant on the disk. Again the relative error and its first two derivatives are $O(s^{-1})$ after a fixed shrinking.

## 4. Two-sign incompatibility for a single near-diagonal graph

For $a_2=b(u+2\Delta)$ put $v=u+\Delta$. Near the axis the parameter $\Delta$ is defined using the branch of the logarithm near 1. First suppose $|\Delta|\le C/s$. In the integral (3) for the endpoints $b(v-\Delta), b(v+\Delta)$ write the point on the segment as
\[
 \xi=b(v)\left(\cosh(\Delta/\beta)-q\sinh(\Delta/\beta)\right),
       \qquad -1\le q\le 1.
\]
The integration measure for the leading average is $dq/(\pi\sqrt{1-q^2})$. The argument $v_q$ of $b$ at this point satisfies
\[
 v_q=v+q\Delta-(1-q^2)\Delta^2/(2\beta)+O(|\Delta|^3).
\]
The hyperbolic cosine in (3) is $1+O(\delta^2/s^2)$. Using (5) and writing $Z=\Phi_h'(v)\Delta$ gives
\[
\begin{split}
 \frac{U(b(v+\Delta),b(v-\Delta))}{F(b(v))}
 ={}& I_0(Z)+\Delta\frac{D_h'}{D_h} I_0'(Z)
              +\frac{\Delta^2\Phi_h''}{2} I_0''(Z)\\
    &-\frac{\Delta Z}{2\beta}\big(I_0(Z)-I_0''(Z)\big)
                  +O(s^{-2}) .                                   \tag{6}
\end{split}
\]
Indeed the relative $O(s^{-1})$ error in (5) changes by $O(s^{-2})$ between $v_q$ and $v$, and the Taylor remainders of the phase have order $O(s|\Delta|^3)$. The constants in (6) apply on a fixed smaller $u$-disk and either mark.

Every zero $\zeta$ of $I_0$ is nonzero and simple by the value at zero and its differential equation, and $I_0''(\zeta)=-I_0'(\zeta)/\zeta$. Thus on a zero of (6), for bounded $Z$,
\[
       \big(\Phi_h'(v)+Q_h(v)\big)\Delta=\zeta+O(s^{-2}),\qquad
       Q_h=\frac{A'-b'}{2(A-b)}-h\left(\frac{A b'}{A'}\right)' .    \tag{7}
\]
Here
$Q_h=D_h'/D_h-\Phi_h''/(2\Phi_h')-1/(2\beta)$, and the $b''/b'$ term cancels exactly. In deriving (7) first obtain $Z-\zeta=O(s^{-1})$, then linearize (6) at that simple zero.

Suppose now the low holomorphic graph has the proposed small displacement at one point of a compact subset of the final disk for $h$. After a subsequence there is a fixed $\zeta$ and the points converge. On a small fixed disk about that limit the near-zero branch continues with $|\Delta|=O(1/s)$ and the same $\zeta$. In fact (6) and Rouché in the variable $s\Delta$ separate the finitely many relevant simple zeros, uniformly over that disk. An equivalent proof uses disjoint fixed small circles in the variable $Z$ around the zeros and continuity of the given graph. On their boundaries (6) cannot vanish for either mark. This argument needs no arbitrary choice between radial determinations. Thus (7) holds throughout that small disk.

On any fixed disk about its center, $a_2-b$ has bound $O(s)$ by the height maximum. On the small disk it is $O(\delta/s)$. The three-circle theorem with arbitrarily large fixed outer radius and the subpower bounds on $\delta^{-1},\beta$ give $|a_2-b|\le s^{-1+\epsilon}$ on every fixed compact, for any $\epsilon>0$ eventually. Consequently $\Delta=-(\beta/2)\log(a_2/b)$ is holomorphic there, with size at most $s^{-1+2\epsilon}$. The high graph and its derivative have no zeros there. Apply three-circle once more, this time to
\[
    (\Phi_h'(u+\Delta)+Q_h(u+\Delta))\Delta-\zeta .
\]
It is $O(s^{-2})$ on the small disk and bounded by a fixed power of $s$ on each fixed disk. Taking the outer radius sufficiently large gives $O(s^{-3/2})$ on the final disk for $-h$. In particular $\Delta\asymp 1/s$ in modulus there. Formula (7) applies on that disk to $-h$, now with the original error $O(s^{-2})$. The two constants must be negatives since $\Phi_{-h}'=-\Phi_h'$ and there are finitely many zeros of bounded modulus. Adding gives
\[
       \frac{A'(u+\Delta)-b'(u+\Delta)}{A(u+\Delta)-b(u+\Delta)}
                      \Delta=O(s^{-3/2}),
\]
impossible because the quotient tends to 1. This proves the second assertion.

## Limits of this mechanism

The pure incoming plane supplies the exact $P(A)$ and the opposite $\Phi_h$ in (1) and (7). A mixed incident wave cannot be inserted with those formulas unchanged. The angular weight in (3) and the square root in (5) are essential. No finite spectral truncation, nonvanishing pressure assumption, or phase choice of a real wave is used. The result still permits a low graph that never comes within the first axis zeros, ramification and loss of such a graph, and distinct components occupying different angular regions. Neither the start control for every physical end nor a contradiction for a lone high graph has been obtained.
