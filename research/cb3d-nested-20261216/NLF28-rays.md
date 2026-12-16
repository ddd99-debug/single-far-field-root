# NLF28. Deep signed radial crossings in every angular direction

Use the physical single-puncture alternative of N207 and the same fixed short-test compactum as N209. This is **not** the primitive compactum of NLF28-primitive. Use the full reduced symmetric marked union of N119 with unbounded maximum-growth slope and the full Green reciprocal of NMA26. Put $f_n=f_n(1)$, $D_n=1+\log(1/\ell_n)$. We have $f_n/D_n\to\infty$ by NMA26-price. A consequence of the two-coordinate estimate N209 is a count for every prescribed angular ray, in particular the two distinct radial marks at the positive alignment.

Recall $x=\Phi(z)$, $y=\Phi(w)$, $s^2=xy$, $U=-\log|z|$, $V=-\log|w|$, $H=V-U$, $d=\operatorname{cap}(K_n)$. In the simultaneous exterior set define
\[
     B(z)=\sqrt{z\Phi(z)/d},\quad B(0)=1,\qquad
        \tau=\frac{s}{y}\frac{B(w)}{B(z)},\qquad
               \tau^2=\frac{w}{z},\qquad H=-2\log|\tau|.                \tag{1}
\]
The square root defining $B$ is holomorphic and nonzero throughout the disk. The displayed formula therefore fixes a holomorphic radial ratio with the physical mark. At $x=y$, $\tau=s/x$ distinguishes the two diagonal marks. There is no component with constant $\tau$ by the graph argument in N207.

Fix any $0<a<b<1$. For large $n$ and sufficiently small $\delta>0$ depending on $n$, set $r=e^{-\delta}$. On the marked normalization, let
\[
       Q_{n,\delta}(p)=\sum_{\tau=p}(U-\delta)_+,
                  \qquad |p|<1,                                       \tag{2}
\]
with the projection multiplicities to $\tau$. There are constants $c,C,\epsilon>0$ depending on the fixed annulus and experiment such that:

1. On $a\le|p|\le b$,
\[
  Q_{n,\delta}(p)\ge c f_n
  \quad\text{except on a set of logarithmic capacity }
                    \le C\exp(-c f_n n^\epsilon).                     \tag{3}
\]
Each such good target has at least $c f_n/D_n$ preimages with $U>\delta$. This holds for individual targets, on the marked cover.
2. Fix an angle $\alpha$. For almost every such $\delta$ the $x$ face $|z|=r$, $|w|<r$ has at least $c f_n/D_n$ crossings of
\[
                \tau\in e^{i\alpha}(0,b),\qquad
                     V-\delta>-2\log b,                              \tag{4}
\]
**counting only crossings at which the argument of $\tau$ decreases** as $\arg z$ increases. The assertion holds simultaneously for any fixed finite or countable list of prescribed angles, including $0,\pi$. At those two angles $w/z$ is positive real, with the mark continued from the corresponding diagonal along the conformal radial segment. Equivalently after one choice of ordinary $\delta$ it holds for almost every angle. The almost-everywhere qualifications make the crossings transverse.
3. The angularly integrated derivative on this deep part satisfies
\[
  \int\sum_{\substack{|w|<r b^2\\ z=r e^{i\theta}}}
     \left(1-\Re\frac{z\,dw}{w\,dz}\right)_+
                \frac{d\theta}{2\pi}
                       \ \ge c f_n/D_n .                              \tag{5}
\]
On $|y|<1/4$ the corresponding unweighted count integral is $O_b(n^{-\epsilon})$. On the remaining part the unweighted count is $O(f_n/\log n)$. Thus the actual angular derivative must be retained. The argument does not locate the winding on the good low labels.

## Proof of the target estimate

For each fixed $n,\delta$ the part $U\ge\delta,\ |\tau|\le1$ is compact: both coordinates are separated from zero and either tending to infinity would force the other to zero. There is a slightly larger compact neighborhood if we replace the lower bounds for both $U,V$ by $\delta/2$. All projections here are locally discrete. Consequently (2) is a continuous subharmonic trace on $|p|<1$, zero near $p=0$, and
\[
 \frac1{2\pi}\Delta Q_{n,\delta}
   =\tau_*\left(\frac{|d\arg z|}{2\pi}\bigg|_{U=\delta,\ V>\delta}\right).
                                                                         \tag{6}
\]
This follows by local power charts and the positive-part formula used in N207. Denote the measure on the right by $\nu$. The mean on $|p|=R<1$ is exactly
\[
             \frac12\int\sum_{y:\,x=\Phi(r e^{i\theta})}
                     (g_n(y)-\delta+2\log R)_+
                            \frac{d\theta}{2\pi}.                     \tag{7}
\]
This is Jensen at zero since $\log(R/|\tau|)=\tfrac12(V-\delta)+\log R$ on the charged face.

For fixed $b<R<1$ the mean in (7) is at least $f_n/3$ for all large $n$ and all sufficiently small $\delta$ at each $n$. Indeed at the radial terminal contact the terms with $|y|>1$ contribute at least $\log |y|$ inside the sum, since $g_n(y)\ge\log(|y|/\ell_n)$ and $\ell_n\to0$. Apply Fatou with persistence of each finite collection of exterior labels as in N207 (4). This uses no uniformity of the lower bound on individual heights in the parameter $n$.

For $|p|<R$, the part of $\nu$ with $|y|<1/4$ has mass $O_R(n^{-\epsilon})$ by N209, since here $g_n(y)-\delta>-2\log R$. The remainder has mass $O(f_n/\log n)$ for small $\delta$, and is supported in $|p|\le C\sqrt{\ell_n}$ by (1) and $g_n(y)\ge\log(|y|/\ell_n)$. To check the mass, at the true contact NMA26-price at $S=n^{1/4}$ bounds the number in $1/8\le |y|\le S$ in mean by $O(n^{-1/4}\log n)$, and the larger count costs at most $4 f_n/\log n$ by the reciprocal log price. The same bound with an enlarged constant holds for the required approaching contours by vague convergence away from zero and the uniform upper tail bound in NMA26-reciprocal §3, taking $\delta\downarrow0$ at fixed $n$ first. This also proves both unweighted bounds in part 3.

The harmonic majorant of $Q_{n,\delta}$ with its own data on $|p|=R$ is at least $c_{a,b,R} f_n$ throughout the target annulus by the disk Poisson kernel and (7). Its difference from $Q_{n,\delta}$ is the disk Green potential of $\nu$ restricted to $|p|<R$. The part supported at $|p|\le C\sqrt{\ell_n}$ from the preceding paragraph contributes $O_a(f_n/\log n)$ there, negligible. For the remaining measure of mass $m=O_R(n^{-\epsilon})$, the potential is at most
\[
                    \int\log(C/|p-q|)\,d\nu_{\rm low}(q).
\]
For clarity, an elementary capacity estimate gives (3). On any compact subset of the exceptional set carrying a probability $\lambda$, if its potential against the displayed low measure is at least $c f_n$ everywhere, then for each $q$, a point in the compact subset nearest to $q$ has distance from any $p$ at most $2|p-q|$. Use this with a bounded-potential subset. For a probability $\lambda$ of finite log energy $I$ with kernel $\log(C'/|p-p'|)\ge0$ on the disk (choose $C'$ sufficiently large), at least half its mass lies on the closed subset where its potential is at most $2I$. Restrict to that subset and normalize, obtaining a probability with potential at most $4I$ there. The nearest-point bound extends this to $4I+\log2$ on the whole disk. Integrating the lower bound $c f_n$ against this restricted probability and interchanging integrations gives
$c f_n\le m(4I+\log2)$. The same reasoning applies to any finite-energy probability supported on the exceptional set by first restricting to compact subsets. Equivalently one may take the compact level set of the continuous $Q_{n,\delta}$ with threshold half the majorant lower bound. This proves (3) by the energy definition of logarithmic capacity. When $m=0$ there is no exceptional set for large $n$.

For $a\le|\tau|\le b$, the moduli of both physical coordinates are bounded above independently of $n$. Indeed if one diverged, the expansion of $\Phi$ at zero and comparability of $|z|,|w|$ would force both to diverge, contradicting R2243. Exterior distortion as in N207 gives $U\le D_n+C_a$. Every good target thus has the asserted number of strictly interior preimages.

## Proof of the crossing count

Choose $b<b'<1$ and work on the compact cut $U\ge\delta,\ |\tau|\le b'$. For any fixed prescribed $\alpha$ we may take $\delta$ so the first boundary face avoids ramification of $z$ and is transverse to the ray of $\tau$ at every point of argument $\alpha$ on this cut. Indeed apart from countably many critical points the level $\arg\tau=\alpha$ on the normalization is a countable union of ordinary real-analytic curve charts. Restrict $U$ to these charts. Its critical and constant levels have measure zero. The countable exceptional critical points of $\tau$ and $z$ add at most countably many levels. Compactness now makes all the crossings on the cut finite. The corner radius may be adjusted in $(b,1)$ to be regular. The same conclusions hold for almost every $\alpha$ at ordinary $\delta$ by the same argument on the first boundary face.

On the radial interval $p\in e^{i\alpha}[a,b]$ the exceptional set in (3) cannot cover an interval of fixed positive length. In fact the proof there with normalized length on any fixed subinterval gives this immediately by its finite log energy. Use a regular good target $p_0$ in the open interval, avoiding the finitely many face crossings also. Apply the argument principle to $\tau-p_0$, using the ray from $p_0$ to zero to measure the winding. The remainder of the path can be stopped at zero because $\tau$ is nonzero on the entire cut and so the total winding there is zero. The face $|\tau|=b'$ cannot meet this segment. At $\tau=t e^{i\alpha}$, $0<t<|p_0|$, the oriented contribution to the winding around $p_0$ minus that around zero is $+1$ precisely when the angular velocity of $\tau$ is negative. The boundary orientation on the $z$ face is increasing $\arg z$. The sum of signed crossings equals the number of preimages of $p_0$, already bounded below by part 1. Dropping negative contributions proves (4). Finally integrate in $\alpha$ on ordinary faces and use the one-dimensional change of variable on each local branch. The derivative of $\arg\tau$ there is $\frac12(\Re(z\,dw/(w\,dz))-1)$. This proves (5).

## Remaining issue

The ratio in (1) avoids an accidental factor of two from interchanging the faces. Its positivity on the two real rays detects a specified continuation from the diagonal. But even a genuine conformal radial alignment need not be an inward normal diameter of a primitive test disk. Large angular derivatives over tiny sets, or winding supplied by the large physical height, have not been ruled out. The result uses N209 with its actual test and the physical pure-end height controls, not a deformation of the physical contact or an extra incident direction. The use of N209 for low labels, taken alone, does not separate all mixed illuminations.
