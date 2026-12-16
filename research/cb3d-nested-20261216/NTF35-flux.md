# NTF35-1. Positive equality flux and necessary angular spread on the marked cover

Use the axial one-puncture alternative and the symmetric reduced marked normalization of N207, N209. Both signs of the physical field are retained. Write $x=\Phi(z),y=\Phi(w)$ in the exterior of the relevant $K_n$, with $U=-\log|z|, V=-\log|w|$. Let $r=e^{-\delta}$, $u=U-\delta,\ v=V-\delta$, where $\delta>0$ is ordinary and sufficiently small at each fixed $n$. Consider both faces of the compact cut $u,v\ge0$. Exclude the countable tie levels with a shared level arc of the two coordinates, as well as critical or nontransverse levels. Such choices are possible by the local real-analytic charts of $U=V$ and of the two individual coordinates, as in N207. Use the measures
\[
 \begin{split}
 dL &=\frac{|d\arg(w/z)|}{2\pi}\quad\text{on }u=v>0,\\
 dJ &=\frac{|d\arg z|}{2\pi}\quad\text{on }u=0<v,\qquad
 dJ =\frac{|d\arg w|}{2\pi}\quad\text{on }v=0<u .
 \end{split}
\]
One has for every harmonic function on a neighborhood of the cut
\[
                          \int h\,dJ=\int h\,dL.                         \tag{1}
\]
More generally $J$ is precisely the swept measure of $L$ under Brownian first exit. In particular restricting the starting measure to any part of $L$ gives a terminal measure dominated by the entire $J$. There is no negatively signed winding correction from nonreal equality curves.

Indeed the continuous function $\psi=(\min(u,v))_+$, extended by zero, has compact support in the exterior product on the actual normalization by the height bound. Its Laplacian divided by $2\pi$ is $J-L$. This follows from the positive-part identity of N207 on each smooth chart. Critical points follow by local power coordinates, and an ordinary corner has bounded one-sided gradient, hence no point mass. Integration by parts proves (1). For continuous first-exit boundary data use the harmonic extension on the interior, bounded throughout the compact cut and continuous to its ordinary piecewise smooth boundary by local sector barriers. One may first apply (1) to this extension on the cut with both thresholds increased by $\epsilon$ and then decrease $\epsilon$ along ordinary levels. There are finitely many corners and arcs on a compact neighborhood, with level lengths in the conjugate coordinates converging under this change. This proves the stated exit identity. Equivalently, $\psi$ is the Dirichlet potential of $L$ in the cut, which gives the same conclusion. No projection is assumed proper at the puncture.

## Necessity on the specified radial mark

Write $s^2=xy$ for the true radial determination. As in NLF28-rays, $B(z)^2=z\Phi(z)/d$ is holomorphic and nonzero with positive square root at zero, where $d=\operatorname{cap}K_n$. Set
\[
           R=\frac{s\,zw}{rd\, B(z) B(w)},\qquad R^2=\frac{zw}{r^2}.
\]
Thus $|R|=e^{-(u+v)/2}$. On a physical signed meridian with $s=|x|$ one has $R=|z|/r>0$. In particular the two real meridians, when both are available, contribute at least $4$ in total mass to $L$ by N207. An opposite radial determination gives the negative value. This is a single specified lift throughout the argument.

For a unit number $\lambda$, let $P_\lambda(q)=(1-|q|^2)/|\lambda-q|^2$. Then for **every** $\lambda$ except the finite possible values $R$ at corners,
\[
          2\int_{\{u=0<v\}} P_\lambda(R)\,dJ
               =\int P_\lambda(R)\,dL
               \ \ge\ c\,\frac{f_n}{D_n},                           \tag{2}
\]
with $D_n=1+\log(1/\ell_n)$ and $f_n=f_n(1)$ as in N207. The left hand factor uses coordinate interchange without changing the prescribed radial label. Indeed $P_\lambda$ is the real part of a holomorphic function on a neighborhood of the cut after substitution, and on $L$
\[
        P_\lambda(R)\ge\frac{1-e^{-u}}{1+e^{-u}}
                   \ge c\,\frac{u}{D_n+C}
\]
by the upper bound in N207. Also $\int u\,dL\ge f_n/2$ for all sufficiently small $\delta$ at fixed $n$ by N207. These prove (2). At an exceptional $\lambda$ the same lower bound applies to the limit from the regularized tests $P_\lambda(tR)$, $t\uparrow1$, and one should not discard a corner charge in taking this limit.

The bound diverges, and the two complete physical meridians alone would already contribute $4-o(1)$ on the right, uniformly in $\lambda$. All labels on the first face with $|y|\ge1/4$ cost only $1+o(1)$ in the left integral before multiplication by two. Indeed on this part $|R|=O(\sqrt{\ell_n})$, and the first-face count there is at most $1+o(1)$ in mean by NFA28-gap and the approaching contour bound in NFA28-energy. This is where the physical one-plane estimates matter.

Let $\beta>0$ be sufficiently small that the N209 bound for the sum of $v$ over $|y|<1/4$ is $O(n^{-6\beta})$, also for the approaching contours in the order of limits just used. For the low part of the first face with $|\lambda-R|\ge n^{-2\beta}$,
\[
                  P_\lambda(R)\le n^{4\beta}(1-e^{-v})
                                         \le n^{4\beta}v .
\]
Thus (2) still has a lower bound $c'f_n/D_n$ on the first face restricted to
\[
             |y|<1/4,\qquad |\lambda-R|< n^{-2\beta}.               \tag{3}
\]
The statement holds for each allowed direction. In particular near $\lambda=\pm1$ it distinguishes the two determinations of the square root at approximate angular conjugacy. Replacing a possible exceptional direction by one within $n^{-2\beta}$ of it gives the corresponding neighborhood conclusion there as well.

For every arc $I$ of the unit circle of length $|I|\ge n^{-\beta}$, the **unweighted** integrated count on that face satisfies
\[
 J\{ |y|<1/4,\quad 0<v<C n^{-2\beta},\quad R/|R|\in I\}
                     \ \ge c'' |I|\frac{f_n}{D_n}.                    \tag{4}
\]
In fact integrate the restricted estimate (3) over the middle half of $I$. Each contributing point lies in (4), since $1-e^{-v/2}\le|\lambda-R|$ and the angles differ by $O(n^{-2\beta})$. Its whole Poisson integral in $\lambda$ is one with normalized arc measure. Finitely many exceptional directions have measure zero. The constants do not depend on $I$. This is a statement on approaching contours at arbitrarily small ordinary $\delta$ for each large $n$. A tied terminal contact after passage to $\delta=0$ should not be removed without a separate argument.

One can replace $R$ by any $((z/r)^a(w/r)^b)$ for positive integers $a,b\le n^\beta$, retaining both faces if $a\ne b$. On the source its modulus is at most $e^{-2u}$. On the first face $1-|R|^2\le 2n^\beta v$ for this test, so the same estimates still apply. These positive-frequency angular projections do not control the opposite-frequency ratio $w/z$.

## What this does not prove

The factor $P_\lambda(R)$ can be arbitrarily large near (3). Small total Green weight does not make this Poisson-weighted integral small. Directions $\lambda=\pm1$ force near conjugacy in disk angles. They do not on their own give a uniform comparison between analytic wall profiles at the two endpoints to the accuracy of their phases. In particular if $R$ is close to 1 it does not follow with a uniform bound that $\Phi(w)$ is close to $\overline{\Phi(z)}$ at the resolution of the true saturated scalar profiles. Neither a regular real double wall nor a contradiction has been constructed here.
