# NGD52-1. A multiscale countertest to using the last primitive and the two signed records in isolation

This is an **analytic local model**, not an obstacle pair or a counterexample to axial nesting. It keeps two holomorphic entries satisfying the actual weighted three-dimensional meridian equation, single-valued exterior test dependence, exact transverse primitives, a common disk trajectory, and coefficient-one asymptotics in the growing high test. It does not impose the two complete physical walls or the full radiation identities. In particular there is no assertion of exact equality at a true high root. The issue tested is whether simultaneous logarithmic drawdown on arbitrarily many scales, with the exact differential of N432 at the last parent, already forces a finite first moment. Even imposing that differential and the growth precision below, it need not.

## 1. Statement

Fix $h=k/2>0$. Use a disk parameter $X$, local physical variable $x=X/4$, exterior parameter $q$, and a single ordinary disk Brownian motion $X_t$ from zero with earlier killing. Put
\[
 B(t)=\log\frac1{1-|X_t|^2}.
\]
We construct a holomorphic $U$ on the disk, $A=x+U/h$ and a pair $Z_\sigma$ for $\sigma=\pm1$ with
\[
 \partial_x\partial_q Z_\sigma(x,q)=
    V(x,q)Z_\sigma(x,q),\qquad V=h^2+\frac1{4(q-x)^2},
 \qquad |x|<1/4,\quad |q|>1/2 .
\]
In particular $G_\sigma(x)=\partial_q Z_\sigma(x,q_0)$, $q_0=3/2$, satisfies exactly $G_\sigma'=V(x,q_0)Z_\sigma(x,q_0)$. All tests are single-valued in this exterior annulus, and on compact low sets their exterior log costs are $O(1+\sqrt{|q|})$. The log of the short amplitude
\[
 f(X)=\log^+\max_{\sigma,\ 1\le|q|\le2}|Z_\sigma(x,q)|
\]
has a global polynomial pressure bound $f(X)\le C(1+\log(1/(1-|X|^2)))$ with a possibly large fixed $C$. On the killed motion,
\[
              {\bf E}\sup_t f(X_t)=\infty,\qquad
            {\bf E}(\sup_t f(X_t))^p<\infty
                    \text{ for some }0<p<1 .                        \tag{1}
\]

At every sufficiently large first absolute hit of $m$ by $|\Re U(X_t)|$, through the stop, write $\sigma$ for the winning sign and $\omega=-\sigma$. Then
\[
\begin{split}
    & c m\le B(t)\le .01m,\qquad c m\le |A|\le C m,\qquad
                \sigma\Re(h A)=m+O(1),\\
    & f(X_t)=m+\tfrac12\log |A-x|+O(1),\\
    & Z_\sigma(x,A)
       =\sqrt{A-x}\,\exp(\sigma h(A+x))+O(e^{(1-c)m}) .              \tag{2}
\end{split}
\]
Here $c>0$ and $C$ may change, and the square-root determination is that of the winning half-plane. For either sign let
\[
 R_\varsigma(t)=\max\big(0,\sup_{s\le t}
                  [\varsigma\Re U(X_s)-B(s)]\big).
\]
We have
\[
\begin{split}
 \log^+\!\sup_{s\le t}|G_\omega(x_s)| &=R_\omega(t)+O(\log m),\\
 \log^+\!\max\!\left(
 |G_\omega(x_t)|,\ \sup_{1\le|q|\le2}|Z_\omega(x_t,q)|
                   \right)&\le R_\omega(t)-B(t)-c m .              \tag{3}
\end{split}
\]
These properties hold at **all** such reached records, without conditioning on the next successful level. They hold also at sufficiently large first hits of the short pressure $f=n$ with $m=|\Re U(X_t)|=n+O(\log n)$. In the weak running price in (3) one may equivalently use the running maximum of the one-sign short pressure minus $B$ with $O(\log m)$ accuracy. Fixed meshes of first one-sign levels approximate this price to within the mesh loss and $O(\log m)$, as detailed below.

## 2. The local analytic system

Choose a large integer $Q$, $b=1/(1000Q)$, $L_j=L_0 Q^j$ and $N_j=\lceil e^{b L_j}\rceil$, $j\ge1$. Here $L_0$ will be sufficiently large after $Q$. Define
\[
       U(X)=\sum_{j\ge1}L_j X^{N_j},\qquad
       E(v)=\frac{2v}{\sqrt\pi}\int_0^1 e^{v(1-s^2)}\,ds .
\]
The series is locally uniformly convergent and $|U|\le C(1+B)$ with $B=\log(1/(1-|X|^2))$. Indeed terms with $b L_j\le 2(B+1)$ have a geometric sum of coefficients $O((B+1)/b)$; for the others use $|X|^{N_j}\le\exp(-e^{b L_j-B}/2)$. The function $E$ is entire, satisfies $|E(v)|\le C(1+|v|)e^{(\Re v)_+}$, and
\[
                    E(v)=\sqrt v\,e^v+O(1)\qquad(\Re v>0)
\]
with the right half-plane root and uniform error. In fact subtract the integral from $s=1$ to infinity from the elementary Gaussian integral, continued on $\Re v>0$. Integrating that tail by parts gives modulus at most $C e^{-\Re v}/|v|$. Set
\[
 F_\sigma(x)=h^{-1/2}\gamma_\sigma e^{2\sigma h x} E(\sigma U(4x)),
             \qquad \gamma_+=1,\quad\gamma_-=i .
\]
This is the short anchor. In the growing half-plane its leading term is exactly $\sqrt{A-x}e^{\sigma h(A+x)}$ with the specified choice of root. The other half-plane has at most polynomial cost. This device avoids zeros of $U$ as square-root branching points for the analytic functions. It only implements the growing asymptotic test.

Prescribe $Z_\sigma(x,q_0)=F_\sigma(x)$ and $Z_\sigma(0,q)=0$ (since $U(0)=0$). On the universal cover of $|q|>1/2$ use the exact Volterra equation
\[
 Z(x,q)=F(x)+\int_0^x\int_{q_0}^q V(v,w)Z(v,w)\,dw\,dv .
\]
Use straight low segments and continued exterior paths. The iterated series converges on compact sets by two ordered factorials and gives a holomorphic solution. The single exterior turn is actually trivial. To see this use the coefficients $P_a(w)$ of $x^a$ in $Z(x,x+w)$ initially in a neighborhood of a fixed exterior circle. They obey
\[
        (a+1)P_{a+1}'(w)=P_a''(w)+(h^2+1/(4w^2))P_a(w).
\]
Every $P_a$ is Laurent polynomial with coefficients $c_j$ satisfying
\[
      c_{-j}=(-1)^j\frac{\prod_{l=1}^j(l-1/2)^2}{h^{2j}}c_j
              \quad(j\ge1).                                        \tag{4}
\]
Start with $P_0=0$. The residue on the right vanishes by (4) at $j=1$. For each nonzero $j$ the next coefficient is
$[h^2 c_{j-1}+(j+1/2)^2 c_{j+1}]/((a+1)j)$.
Substitute (4) to get the same relation for the new positive and negative coefficients. The integration constant is unrestricted by (4). The Taylor series in $x$ before and after one turn therefore agree, and analytic continuation proves single-valuedness.

A consequence of the same two-factorial series is the estimate
\[
 |Z_\sigma(x,q)-F_\sigma(x)|
 \le C(1+|q|)e^{C\sqrt{1+|q|}}
                    \int_0^1 |F_\sigma(t x)|\,dt,\quad |q|\ge1.    \tag{5}
\]
Indeed use a test path of length $O(1+|q|)$ in $|q|>1/2$, keep the first low integration unestimated, and bound the rest by factorials of orders $j-1$ and $j$ at iteration $j$. The derivative $G_\sigma(x)$ is bounded by $C\int_0^1 |F_\sigma(t x)|\,dt$ directly from $G_\sigma'=V F_\sigma$. These estimates prove the two growth assertions of §1.

## 3. True disk motion and its stopping

Write $M_j=4\log L_j$. Let $\tau_j$ be the first hit of $|X|=e^{-M_j/N_j}$ and $\eta_j$ that of $|X|=e^{-1/(10N_j)}$. These are ordered $\tau_j<\eta_j<\tau_{j+1}$. Use only actual earlier stops:
* Between $\tau_j$ and $\tau_{j+1}$ kill at displacement $K M_j/N_j$ from $X_{\tau_j}$, $K$ a sufficiently large fixed constant.
* At $\eta_j$ kill unless $\Re X^{N_j}$ has attained both $+.4$ and $-.4$ on $[\tau_j,\eta_j]$ and is now of modulus at most $.01$ **in real part**.
* On $[\eta_j,\tau_{j+1}]$ kill on $|\Re X^{N_j}|\ge .02$.

There are constants $a_0,a_1>0$, independent of sufficiently large $Q,L_0,j$, such that conditionally at $\tau_j$ the probability to survive through $\tau_{j+1}$ is between $a_0$ and $1-a_1$. To check this use the lifted coordinate $\zeta=-N_j\log X$, with time changed, centered horizontally in argument by a multiple of $2\pi i$ if needed. Then $X^{N_j}=e^{-\zeta}$ and the starting real coordinate is $M_j$. With probability bounded below it reaches $\Re\zeta=2$ within distance $K M_j/4$ of its start, by ordinary half-plane scaling (one can keep the motion within a fixed scaled tube up to a transversal crossing). This respects the displacement cap by integrating the inverse derivative $|X|/N_j\le1/N_j$ along a straight segment. From there the initial argument modulo $2\pi$ is arbitrary. With uniformly positive probability follow fixed-width tubes successively near $\zeta=.5,\ .5+i\pi,\ .5+i\pi/2$ up to $2\pi i$ translations, without first hitting the line $.1$. Then follow toward real part zero with $|\cos(\Im\zeta)|<.009$ through the line $.1$ and as far as the line $N_j M_{j+1}/N_{j+1}$. All these tube probabilities have positive lower bounds independent of the parameters by bounded lengths, fixed widths, and ordinary Brownian scaling on successively overlapping disks; the last traversal may be tested by continuing a free planar motion past zero. This proves the lower bound. A tube instead leading to the line $.1$ with $|\cos(\Im\zeta)|>.5$ supplies the upper bound on success, regardless of earlier sign values. Fix $Q$ so large that $Q a_0>1$ and $Q>100$, then choose $L_0$ large enough for the geometric estimates and the cuts.

Hereafter consider every reached layer, even an unsuccessful one up to its first failing stop. On $[\tau_j,\tau_{j+1}]$ the real parts of all previous powers satisfy $|\Re X^{N_i}|\le .021$ for $i<j$. Indeed the limit at each prior transition is bounded by $.02$ and
\[
        N_i\sum_{\ell=i+1}^\infty K M_\ell/N_\ell<.001
\]
for $L_0$ large. All powers with $i>j$ contribute $o(1)$ in total to $U$ by the upper radius bound (the next one contributes at most $L_{j+1}^{-3}$). These estimates remain true in real part on the radial segment $tX$, $0\le t\le1$, for previous and later powers. In particular
\[
        \sum_{i<j} L_i |\Re X^{N_i}|\le .022 L_{j-1}.
\]
On $[\tau_j,\eta_j]$ the disk depth satisfies
\[
                         B=b L_j+O(\log L_j)
\]
by the displacement bound and the upper radius. On the allowed remaining part there are no new large absolute records relative to the already observed $.4 L_j$ cuts. The running scalar maximum is at least $.39L_{j-1}$ for a reached layer $j\ge2$, and each sign has reached that size on the preceding layer. Thus any sufficiently large first absolute record $m$ occurs on an initial segment $[\tau_j,\eta_j]$, with $.39L_{j-1}\le m\le1.1L_j$. There $B=.001 L_{j-1}+O(\log L_j)$. Statements at the layer-crossing instants can use either adjacent estimate where both apply. The negligible finite initial portion before $\tau_1$ is compact.

## 4. Radial cancellation and the full endpoint prices

At an initial-segment position in layer $j$ write $M_\varsigma=\varsigma\Re U(X)$. Then
\[
    \log^+\!\int_0^1 |F_\varsigma(t x)|\,dt
       \le \max(.023 L_{j-1},M_\varsigma-b L_j)+O(\log L_j).       \tag{6}
\]
For $t\le1-M_j/N_j$ the current power is attenuated by $e^{-M_j}$, and all other real parts have the preceding bounds. On the short terminal portion the old powers change in sum by $o(1)$ since $M_j\sum_{i<j} L_iN_i/N_j=o(1)$. The real part for the current term is multiplied by $t^{N_j}\in[0,1]$, hence the total signed real part is at most the larger of $.022L_{j-1}$ and $M_\varsigma$, up to $o(1)$. The length costs $b L_j-O(\log L_j)$ in negative log. The asserted estimate follows from the polynomial prefactor in $F$. On the retained final portion after $\eta_j$ a cruder $.03L_j+O(\log L_j)$ bounds the short prices and (6), since the real parts throughout its radial test are small.

At a large first absolute record, (5) and (6) give a relative exponential saving in every winning short test compared with $F_\sigma$, and the opposite short and primitive prices are at most $.023 L_{j-1}+O(\log L_j)$. Also $|U|\le C L_j$ and $m\ge .39 L_{j-1}$, with fixed $Q$, so the additional $O(\sqrt{|A|})$ log cost in (5) at $q=A$ is absorbed by the same saving. The leading term of $F_\sigma$ therefore proves (2). All estimates hold also at sufficiently large first hits of $f=n$: the previous completed layer has reached short log at least $.38L_{j-1}$ by (5),(6) at each signed peak; later after $\eta_j$ the crude bound precludes a new record. Thus in the current layer necessarily $|\Re U(X)|\ge .37L_{j-1}$ by (5),(6), and the same comparison gives the stated conversion.

## 5. Retrospective choice and drawdown

For the opposite sign at the tested contact $t$ in layer $j$, $R_\omega(t)\ge .37 L_{j-1}$ by the previous layer's signed attainments. For every earlier time of every preceding layer $i\le j$, use (6) on the initial portion, where $b L_i=B+O(\log L_i)$, and the crude $.03L_i+O(\log L_i)$ bound after the completed cut for $i<j$. The latter is far below $R_\omega(t)$. With (5) these give
\[
 \log^+\sup_{s\le t}|G_\omega(x_s)|\le R_\omega(t)+O(\log m).
\]
The terminal upper bound in (3) follows directly from (6) in the opposite sign and $B(t)=.001 L_{j-1}+O(\log L_j)$.

A time $s_*$ maximizing the price $R_\omega(t)$ lies in an initial segment of layer $j-1$ or $j$ for large $j$, by the size lower bound and the crude estimates. Set $X_*=X_{s_*}$. The multiplier $V(x_*,q_0)$ is bounded away from zero since $|x_*|<1/4$, $q_0=3/2$ and $h$ is positive real. Then $|G_\omega'(x_*)|\ge c_1 e^{\omega\Re U(X_*)}$ by the exact anchor and its growing asymptotic. On the disk about $X_*$ of radius
\[
                      (1-|X_*|)/(1+m)^3
\]
this derivative differs from its central value by a relative $o(1)$. Indeed the polynomial bound on $U$ and Cauchy on a disk of half the boundary distance give $|\nabla U|\le C(1+B(s_*))/(1-|X_*|)$ there. Use (2)'s elementary anchor asymptotics with $\omega\Re U(X_*)\ge .37L_{j-1}$. The incoming trajectory from zero has met that little circle. Integrating the derivative along the straight chord from that earlier point to the center, with the factor $1/4$ for the physical variable, shows at least one endpoint has
\[
               \log |G_\omega|\ge
               \omega\Re U(X_*)-B(s_*)-O(\log m).
\]
This argument makes no conditional probability estimate at $s_*$. It proves (3) even for the retrospective maximum.

At the same $s_*$ the one-sign short log differs from $M_\omega$ by $O(\log m)$ by (5),(6); at earlier points the one-sign short log is bounded by the maximum of $(M_\omega)_+$ and $.023L_{i-1}$ up to $O(\log m)$ on the initial part and by the smaller final-portion upper bound on each completed layer. Subtracting $B$ and taking the supremum proves the price replacement asserted in §1. Finally for any previous time $s'\le s_*$ one has $B(s')\le B(s_*)+O(\log m)$ by the layer ordering and the upper radii. Thus using instead the absolute first one-sign reach of a level just below the short log at $s_*$ loses no more than the level mesh plus $O(\log m)$ in the lower estimate, and the upper is unchanged.

For (1), the probability to survive $j$ consecutive layers is at least $a_0^j$, giving a true short maximum at least $.38 L_j$ for large $j$. Since $Q a_0>1$ the first moment diverges. Survival to arbitrarily many layers has probability zero by the uniform upper bound $1-a_1$ for each layer. The supremum through a first failed layer $j$ is $\le C L_j$. For sufficiently small $p>0$ one has $(1-a_1)Q^p<1$, proving the finite positive moment.

## 6. Limit of the countertest

The same local $X$ and the same radial primitive estimates work for the entire history, including between successive actual absolute records. This answers the purely probabilistic question of whether a retrospective logarithmic loss of the form in N432, even for two analytic entries on a common disk with compact-source growth at fixed interior starts, implies a finite first moment. It does not. The earlier killing and the local disk geometry have been stated explicitly. In particular there is no full exterior coordinate, no proper active relation, and no unobserved assumption that the small relative errors in (2) vanish. The model does not include the large *interior* weak price carried by a different vertex in N416, the opposite exact weighted identity at the same high root, or the actual low-to-low comparisons and independent physical radiation purity. It supplies no counterexample to the problem.
