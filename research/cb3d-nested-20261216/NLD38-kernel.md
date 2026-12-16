# NLD38-4. An interior two-leg bound with a long regular-singular continuation

Use NLD38-3 at a regular level $q$. The true coordinates are $x,y$ with
\[
 D=|x-y|>0,\quad |x|,|y|\le C\ell_q,\quad
 d_x=\operatorname{dist}(x,K_q)\le 2D,\quad
 d_y=\operatorname{dist}(y,K_q)\le3D
\]
and both are interior to $\Omega_q$. We use physical $x,y$ in this note. Write $z_i=R_i e^{i\theta_i}$ for their two disk parameters. Thus $R_i$ are bounded below by a fixed positive constant by the expansion at the pole. The physical $K_q$ is the comparison compactum. The Riemann formula below is for the actual continued fields.

## Two terminal arcs

The pseudohyperbolic separation of $z_1,z_2$ is bounded below absolutely, with a constant allowed to depend on the preceding bounds. Indeed in a disk of radius $c(1-R_1)$ about $z_1$ avoiding the pole the quarter theorem gives $(1-R_1)|\Phi_q'(z_1)|\le C d_x$. Distortion on a sufficiently small fraction of that disk implies $|\Phi_q(z)-x|<D$ there. This proves the assertion.

Draw the two paths as in NLG37-low, now bending backwards with angles
\[
   \theta_1\pm\kappa(R_1-r),\qquad \theta_2\mp\kappa(R_2-s).
\]
Choose the signs to increase the shorter angular distance, with $\kappa\in(0,1/10)$ fixed. The paths from their physical starts $a,b$ of modulus 2 to the two endpoints are disjoint. More precisely their parameter separation is bounded below by a constant times
\[
             |r-s|+\min(r,s)(1-\min(r,s)).
\]
Indeed the angular separation is bounded below by a fixed multiple of the original angular separation plus the two traversed backwards radial distances, including if the original separation is near $\pi$. Also $|R_1-R_2|$ is at most $|r-s|$ plus the two traversed radial distances. Use the terminal pseudohyperbolic bound and the lower bounds for $R_i$ to get the displayed estimate. The physical starting radii are $d/2+O(d\ell_q)$, $d=\operatorname{cap}K_q$, from the expansion and univalence near zero, as in NLG37-low. The distances of the moving points to the opposite starts are uniformly positive by that same argument: near physical radii at least 1 their parameters are comparable to $d$, with angular separation bounded below, and further in the physical distance is immediate. Along either path the distance to either endpoint is bounded below by $c\,r(1-r)|\Phi_q'|$ at a moving parameter of modulus $r$ for the opposite endpoint. For its own endpoint this also holds once $R_i-r\ge c_0 R_i(1-R_i)$ for fixed $c_0>0$. Use the quarter theorem at the moving point and the parameter inequalities. The differential metric is $d\lambda=|dr|/[r(1-r)]$. At small logarithmic depth $t=-\log r$ this is comparable to $dt/t$ in the backwards direction.

On either leg one can take an initial backwards portion on which physical displacement from its endpoint is at most $c_2D$ with small fixed $c_2$. One always has such a portion through $R_i-r=c_0 R_i(1-R_i)$ for a sufficiently small fixed $c_0$, by distortion and the distance assumptions above. A longer portion with the small displacement property may instead be used. In either case write $\lambda$ for elapsed metric after that portion on the leg being considered.

## The genuine kernel

With the joint radial determination on the two paths, the weighted solution $Z=\sqrt{x-y}\,U_j$ satisfies
\[
 Z_{\xi\eta}=(-k^2/4+1/[4(\xi-\eta)^2]) Z
\]
in moving variables. Use the legwise kernel $\mathcal R$ in NAP36-kernel (2) and NLG37-low (5), with
\[
 P=(x-\xi)(y-\eta),\quad Q=(x-y)(\xi-\eta),\quad \tau=P/Q.
\]
Thus on the first leg $\eta=b$, and on the second $\xi=a$. The determination starts at the regular germ $\tau=0$ on each terminal side. In the initial small-displacement portion $|\tau|\le1/2$, and
\[
      |\mathcal R|\le C,\qquad |d\mathcal R|\le C\,|d\xi|/D           \tag{1}
\]
on the first leg, and correspondingly on the second. After this portion we have
\[
 \begin{split}
 |d\log\tau|+|d\log(1-\tau)|+|d\log Q|&\le C d\lambda,\\
 |\mathcal R|+|d\mathcal R|/d\lambda&\le C e^{C\lambda}.              \tag{2}
 \end{split}
\]
This is exactly the regular-germ argument of NLG37-low. It uses the moving distances to the two endpoints and to the opposite start verified above. The second bound alone could be too expensive on a very long continuation. We claim that if the metric after the initial portion has total length at most $M\ge2$ then also
\[
      |\mathcal R|+|d\mathcal R|/d\lambda
                    \le \exp(C\sqrt M\log(eM)).                       \tag{3}
\]

First handle the hypergeometric entry $F_0(\tau)$ and its derivative, $F_0={}_2F_1(1/2,1/2;1;\tau)$. Away from three small neighborhoods of $0,1,\infty$ the total Euclidean variation of $\tau$ is $O(\sqrt M)$, and the same holds in a fixed enlargement of this compact region. Indeed there $|\xi-x|\asymp D$ and $|d\tau|\le C|d\xi|/D$ on the first leg, with the exchanged version on the second. We have
\[
 \int_{\text{this region}}\!
        (r(1-r)|\Phi_q'|)^2\,d\lambda\le C D^2 .
\]
To verify it, divide the metric parameter into intervals of a small fixed length. For each interval meeting this region take one point there. A parameter disk of radius a small multiple of $r(1-r)$ about this point avoids the pole, and all derivatives in the interval are comparable there by distortion. The image of the disk has area comparable to the squared integrand and is contained in a disk of radius $C D$ about $x$ because the quarter estimate bounds $r(1-r)|\Phi_q'|$ by $C|\xi-x|$. These parameter disks have bounded overlap by the radial metric, and their images inherit the overlap by univalence. This proves the integral bound. Cauchy-Schwarz proves the variation claim.

The continuation can therefore be divided into $O(1+\sqrt M)$ excursions in the three neighborhoods, and the intervening compact pieces. For example start a counted excursion upon reaching a smaller neighborhood and leave on reaching the outside of a fixed larger one. Each full return across the collar costs a fixed positive amount of variation in the enlarged compact region. In the compact pieces the two-component hypergeometric system costs a factor $\exp(C\sqrt M)$ altogether because its coefficient is bounded with respect to $|d\tau|$ there.

For clarity on growth in an excursion, take local coordinate $u=\tau,1-\tau$ or $1/\tau$, respectively. In each case the solution has the form
\[
     u^\gamma\{ c_1 A(u)+c_2[A(u)\log u+B(u)]\},\qquad
     \gamma=0,0,1/2 ,
\]
with holomorphic $A,B$ and $A(0)=1$. Indeed the hypergeometric equation is unchanged by $\tau\mapsto1-\tau$, and substitution of $u^{1/2}F(u)$ at infinity gives the same equation in $u$. At zero the regular solution is $A=F_0$; reduction of order uses the primitive of $1/[u(1-u)A(u)^2]$, equal to $\log u$ plus a holomorphic function for small $u$. Normalize the logarithm at the entrance of each excursion. Its change is $O(M)$ by (2). Entrance coefficients are bounded by a constant times the entering vector because the entry occurs on a fixed circle and the two local solutions have nonzero Wronskian. If the very first point is inside the zero neighborhood, use its original regular germ. There can be no initial singular determination there. Since $\gamma\ge0$ is real, the values and the logarithmic derivatives $u\,d/du$ of these solutions are bounded by $C(1+M)$ times the entering bound throughout each excursion. In particular the cost per excursion is polynomial even allowing all the winding. This proves (3) for $F_0$ and $dF_0/d\lambda$.

For the whole kernel use the continued identity
\[
 P^m F_m(\tau)
       =m Q^m\int_0^\tau (\tau-z)^{m-1} F_0(z)\,dz,\quad m\ge1 .
\]
Take the straight segment in the regular germ to the base of the continued part and then the actual path. Along each leg $|Q|\asymp D$, $D\sup|\tau|\le C$ and $D\int|d\tau|\le C(1+M)$ by (2) and bounded positions. These estimates bound the integral with its prefactor by $m C^m(1+M)$ times the preceding bound. Differentiation costs another polynomial in $m$ and constant times $d\lambda$; use (2) and $D|d\tau|\le C d\lambda$, including the moving endpoint at $m=1$. The two factorials in the kernel series absorb these factors and the fixed powers of $k$. This proves (3) for the full kernel. The same proof applies if the first regular portion was lengthened but remains in the small-displacement disk.

The bounds (1)–(3) retain the inverse-square term, both radial determinations and all monodromy acquired on each genuine leg. No estimate assumes analytic crossing of a physical wall or a choice of a single-valued phase of the total field.