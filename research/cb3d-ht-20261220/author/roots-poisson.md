# A circular Poisson test for a physical exposed arc

## Result and notation

Use the problem's fixed plane wave $p(x)=e^{ikd\cdot x}$. Take orthonormal real vectors $e_1,e_2$ and identify their oriented plane with $\mathbb C$ in these coordinates. Allow a common change of real origin. The constant unit phase of the incident wave from such a translation is retained, or the entire field is divided by it. Assume the projection of $d$ to the plane is nonzero.

Let $B$ be any legal obstacle, and let its closure lie **strictly** in the ball of radius $b$ centered at the origin in these coordinates. Thus
\[
                          \max_{y\in\bar B}|y|<b.                                   \tag{P1}
\]
Suppose an exposed open subarc of another legal obstacle $A$ is given by
\[
 x(\theta)=f(e^{i\theta})(\cos\theta\, e_1+\sin\theta\,e_2),\qquad
 x(\theta)\in\partial A\cap G_B\cap\partial E,
\]
where $f$ is real positive and real analytic on this subarc. Here $E$ is the unbounded common fluid component. Put $g(w)=wf(w)$ for the holomorphic germ and take a point $\theta_0$ in the subarc with $|g(e^{i\theta_0})|>b$.

**Theorem.** If this germ $f$ is single-valued meromorphic in $0<|w|<1$ and holomorphic across the entire unit circle, then equal columns require
\[
 \begin{split}
 H(\theta)&=\log^+\frac{|g(e^{i\theta})|}{b},\\
 |D|H(\theta_0)&<
       \left.\frac{d}{d\theta}\arg(g(e^{i\theta}))\right|_{\theta=\theta_0}=1.
                                                                  \tag{P2}
 \end{split}
\]
An arbitrary isolated singularity at zero is allowed. Here $\log^+t=\max(0,\log t)$, with value zero at $t=0$. The symbol $|D|$ acts by $|n|$ on the $n$th Fourier mode. At a point of local smoothness it can be evaluated by
\[
 |D|H(\theta_0)=\frac1{4\pi}\operatorname{PV}
 \int_{-\pi}^{\pi}\frac{H(\theta_0)-H(\theta_0+t)}{\sin^2(t/2)}\,dt .
\]
Only the chosen arc need be a real physical wall. The values of $f$ beyond it belong to its analytic continuation. No smoothness beyond legality is required on the remaining walls.

The same inequality holds if one starts with a total field equal to this fixed incident wave plus any outgoing field smooth outside a smaller concentric ball about this origin, vanishing on the arc strictly outside radius $b$. In particular for the common source sphere centered at $0$, take $r_c<b<\min f$ when the meridian is a full positive radial graph. In this case (P2) reads
\[
                             |D|\log f<1.                           \tag{P3}
\]
Here the graph must still satisfy the stated continuation hypothesis. The last part of the proof gives a version without this hypothesis, at the cost of including other simultaneous complex roots.

## Proof

### The two analytic continuations

Equal columns give $U_B=U_A$ on $E$ and hence $U_B=0$ on the arc. The physical total and its real-locus conjugate have the representations
\[
 e^{\pm ikd\cdot z}
     -\frac1{4\pi}\int_{\partial B}
           \frac{e^{\pm ik R_y}}{R_y}\,q_\pm(y)\,dS,
 \qquad q_+=\partial_{\nu_B}U_B,\quad q_-=\overline{q_+},
 \quad R_y^2=(z-y)\cdot(z-y).
\]
These are the sound-soft Dirichlet Green formula and its conjugate, starting with positive square roots in the real exterior. In the version with a general outgoing correction, apply exterior Green representation to that correction on an intermediate sphere of radius strictly less than $b$. This allows both the displayed kernels and their first source normal derivatives, with smooth data on the sphere. In either version the supports are contained in the ball about this origin of some radius $b_0<b$.

Introduce two independent complex variables $w,G$ with $0<|w|\le1$, $|G|>b$. Put
\[
 S=G/w^2,\quad z=\tfrac12(G+S)e_1+\tfrac1{2i}(G-S)e_2 .
\]
For $G=g(w)$ and real angular parameter on the given arc this gives exactly $x(\theta)$. In general $z\cdot z=GS$, and $|z|^2=(|G|^2+|S|^2)/2$, using the Hermitian norm in the latter identity.

The real characteristic circle $C_z=\{y:(z-y)\cdot(z-y)=0\}$ has center $\Re z$, radius $|\Im z|$, normal $\Im z$, and degenerates to a point for real $z$. Its two ends in the chosen plane are $G$ and $\overline S$. They are nearest and farthest from the origin since the origin belongs to that plane. Hence
\[
                   \min_{C_z}|y|=|G|>b .
\]
One can take the roots $R_y$ jointly holomorphic by using $R_0=G/w$ and continuing along the real segments from zero to each source point $y$. No radicand vanishes on these segments. For example multiply $R_0$ by the exponential of the line integral of half the logarithmic differential of the radicand along the segment. This also proves smooth dependence on $y$ and local holomorphy near the boundary $|w|=1$, $|G|>b$. On our real arc the resulting roots are the positive ones. Hence both representations, denoted by $V_\pm(w,G)$, are holomorphic functions on the indicated interior. The support gap also gives continuity up to $|G|=b$ for $w\ne0$, with the same statements in a neighborhood of each such point.

### Control at the missing end of the angular disk

At any simultaneous zero $V_+=V_-=0$ we have the following estimates, with constants depending on the experiment and the fixed support and data. Write $q=|w|$.

* For each $\epsilon>0$, $|G|$ is bounded for $q\ge\epsilon$, $|G|\ge b$. Otherwise $|z|\to\infty$ with $|z\cdot z|\ge c_\epsilon|z|^2$. The radicands for all the source segments lie in the disk of center $z\cdot z$ and radius $O(|z|)$. Thus all the square roots agree with the single branch there fixed by $R_0$. They have moduli comparable to $|z|$, and their imaginary parts differ from that of $R_0$ by $O_\epsilon(1)$. Source derivatives of $R_y$ are bounded. Therefore the product of the two layer terms has modulus $O_\epsilon(|z|^{-2})$, contrary to the reciprocal incident factors.
* For sufficiently small $q$, at every such zero,
\[
              \Re\big((d\cdot z)^2\big)\ \ge\ c |z|^2
                         \ \ge\ c'|G|^2 q^{-4}.                   \tag{P4}
\]
Indeed $|z|\asymp |G|q^{-2}$, $|z\cdot z|\le 2q^2|z|^2$, and $|z|\gtrsim q^{-2}$. Hence $|R_y|\le C q |z|$. Also $|R_y|\ge b-b_0$. To see the latter, decompose $\Re z-y$ into a component of length $l$ perpendicular to $\Im z$ and one of signed length $t$ parallel to it. The squared modulus of the radicand is
\[
 ((l-|\Im z|)^2+t^2)((l+|\Im z|)^2+t^2).
\]
The first factor is the squared distance from $y$ to $C_z$. The second is no smaller. The real case is immediate. Thus the layer kernels and their source normal derivatives are bounded by $C(1+|z|)e^{C q|z|}$. The larger of the two incident moduli gives
\[
           k|\Im (d\cdot z)|\le C+\log(1+|z|)+C q |z| .
\]
The coefficient of $S$ in $d\cdot z$ is $(d\cdot e_1+i d\cdot e_2)/2\ne0$, so $|d\cdot z|\gtrsim |z|$ there. These estimates imply (P4) uniformly as $q\to0$. This step needs the fixed plane term and its real-locus conjugate.

### A maximum principle and a strict boundary derivative

Consider the connected component $\mathcal D$ of $0<|w|<1$, $g$ finite and $|g|>b$, adjoining the selected arc at $\theta_0$. By holomorphy and the identity theorem $V_\pm(w,g(w))=0$ throughout it. The first estimate excludes any pole on its closure in the punctured disk. Every boundary point in that disk thus has $|g|=b$. Let $P[H]$ be the usual harmonic Poisson extension to the unit disk. Then
\[
                    \log(|g(w)|/b)\ \le\ P[H](w)
                          \qquad(w\in\mathcal D).                \tag{P5}
\]
For a direct proof let $J=\Re((d\cdot z(w,g(w)))^2)$. The two estimates show that $J\ge -C$ throughout the component for a single constant. For any $\lambda>0$ subtract $\lambda(J+C)$ from the left of (P5). The difference from $P[H]$ is harmonic on $\mathcal D$, has nonpositive upper boundary limits away from zero and tends uniformly to $-\infty$ on approach to zero there, by (P4). Apply the maximum principle and let $\lambda\downarrow0$.

The inequality in (P5) is strict in the interior. Otherwise equality holds throughout $\mathcal D$ and positivity of $P[H]$ forbids a boundary point in the punctured disk. Then $\mathcal D$ is the entire punctured disk, and $b<|g|\le b\exp\|H\|_\infty$ there. The removable singularity at zero has a nonzero value $g(0)$. Taking $w$ to zero on a ray with $(d\cdot e_1+i d\cdot e_2)g(0)/w^2$ purely imaginary contradicts (P4).

At the chosen point the two sides agree on the outer boundary, are smooth up to a small open interval of that boundary, and the component fills an interior collar there. Hopf's lemma therefore gives
\[
 \partial_q P[H](e^{i\theta_0})<
    \left.\partial_q\log |g(qe^{i\theta_0})|\right|_{q=1}.
\]
The left side is $|D|H(\theta_0)$ by the Poisson formula, using a symmetric second difference at this smooth point for the displayed singular integral. The right side is $\partial_\theta\arg g(e^{i\theta})$ there by the Cauchy-Riemann equations, equal to one by positivity of the real radius. This proves the theorem.

## A test for additional roots without the global continuation hypothesis

Use only the given real analytic arc, allowing its germ to develop arbitrary branching or obstruction beyond it. Define $M(\theta)$ as zero or the largest positive value of
\[
            \log(|G|/b),\qquad V_+(e^{i\theta},G)=V_-(e^{i\theta},G)=0,
                     \quad |G|\ge b ,
\]
whichever is larger, taking zero if there are no roots. This includes complex radii $r=G e^{-i\theta}$. The function $M$ is bounded and upper semicontinuous by the first compactness estimate and continuity of the layer terms. The following holds along the given germ on the disk side of the arc:
\[
                     \log(|g(w)|/b)\le P[M](w).                    \tag{P6}
\]
To prove this, let $\mathcal Z$ consist of non-isolated points of the common analytic zero set in $0<|w|<1$, $|G|>b$. It is relatively closed. No fiber over fixed $w$ contains an analytic curve of common zeros, by the first boundedness estimate and the one-variable identity theorem in the connected radial domain. Each point of $\mathcal Z$ has a nonconstant local holomorphic curve through it in the zero set, with nonconstant $w$ coordinate. Here is one justification of this analytic fact. At least one equation is nontrivial in $G$ on the selected fiber. Use Weierstrass preparation in $G$ on it and factor the resulting local holomorphic polynomial into irreducible factors. Some factor contains a sequence of common zeros approaching the point. Its discriminant is nonzero off the center of a sufficiently small punctured base disk since the factor is irreducible in characteristic zero. Its roots there have finite permutation monodromy. A finite power covering of the punctured disk makes them single-valued, and all extend to the center by boundedness. On at least one such branch the second equation has accumulating zeros and hence vanishes identically. This is the required curve.

Majorize $M$ by any continuous $M_1\ge M$. On $\mathcal Z$, subtract $P[M_1]$ and the same $\lambda(J+C)$ as before from $\log(|G|/b)$, now using $z=z(w,G)$. A positive maximum would be attained on a compact subset of $\mathcal Z$, since all upper boundary limits are nonpositive, including at $q\to0$ by (P4). At every maximizing point the difference is constant on a local curve through that point by the ordinary harmonic maximum principle after parametrization. The projection of the maximizing set to the $w$ plane would be both compact and nonempty open, which is impossible. Let $\lambda\downarrow0$ and take continuous majorants decreasing to $M$. Such majorants are given for example by $\sup_{\phi}(M(\phi)-n\,\mathrm{dist}(\theta,\phi))$ on the circle. Dominated convergence of the Poisson integrals proves (P6), since our germ lies in $\mathcal Z$ near the arc.

For a concrete consequence, take any continuous $H\ge0$ agreeing with $\log(|g|/b)$ on the selected small real arc. If $\delta=|D|H(\theta_0)-1>0$, then for every sufficiently small $t>0$,
\[
       \sup_\theta (M-H)(\theta)
        \ \ge\ \log(|g((1-t)e^{i\theta_0})|/b)-P[H]((1-t)e^{i\theta_0})
        \ \ge\ \tfrac12\delta t .                               \tag{P7}
\]
The last inequality follows by the boundary derivative calculation. Thus if $H$ is built from the larger of two proposed real radii at each angle, clipped at $b$, an additional simultaneous root of strictly larger modulus is forced at some real angle. This does not require counting only simple roots. An extra root need not be real and need not be a third wall. Consequently (P7) alone does not exclude a two-wall solution with unrestricted extra roots. Formula (P2), which uses the global single-valued germ, is independent of all extra roots.

## Actual half-turn pairs excluded at every scale

Here the center for reading the arc is displaced from the star center. The displacement is built into the geometry. The estimates do not replace the center of the support ball in (P1) while retaining the old complex polar coordinates.

Take the usual real coordinates $X,Y,Z$, with $d$ along $Z$ and $e_1,e_2$ along $X,Z$ respectively. Fix an odd integer $n\ge100001$. Write $t_*=1/4$, $s_*=\sqrt{1-t_*^2}$ and
\[
 \begin{split}
 L&=\frac{t_*+s_*}{s_*(s_*-t_*)}-n t_*^{n-1}
                          +\frac{2n+1}{100}t_*^{2n},\\
 \ell(t)&=Lt+t^n-t^{2n+1}/100,\qquad F(t)=e^{\ell(t)},\\
 c&=t_*F(t_*),\qquad M_0=F(1),\qquad b=M_0-c .
 \end{split}
\]
Let $C=(c,0,0)$ and use the half-turn $T(X,Y,Z)=(2c-X,-Y,Z)$ about the line through $C$ parallel to $d$. A translation puts this into the normalized half-turn form without changing $e^{ikZ}$. Take $A$ radial about the origin with radius
\[
          F(u_X)+\eta u_Y(1+u_Z/3)(u_X-t_*)^4
                          \qquad (u\in S^2),
\]
where $|\eta|$ is sufficiently small, and take $B=TA$. Nonzero $\eta$ is allowed. We claim these are legal half-turn templates radial about **$C$** with a single simple orthogonal crossing, and they never give equal columns.

For the elementary bounds, $1.7<L<1.8$, $.38<c<.4$, $14<M_0<17$, and $\ell'\ge L$ on $[-1,1]$. These follow directly by substitution, using $|t|^{2n}\le|t|^{n-1}$ in the derivative. First set $\eta=0$. Strict star shape about $C$ follows from positivity of
\[
      (F(t)u-C)\cdot\big(u-\ell'(t)(e_1-tu)\big)
      =F(t)-ct+c(1-t^2)\ell'(t)
\]
with $t=u_X$. Indeed $C$ is interior and every intersection of a ray from it is an outward transverse crossing. The radius $D(t)=|F(t)u-C|$ increases strictly since
\[
       D D'=F\big[(F-ct)\ell'-c\big]>0 .
\]
For $t\ge0$, $F-ct\ge1-c$, for $-.6\le t\le0$ it exceeds $e^{-1.09}$, and for $t\le-.6$ it exceeds $e^{-2.8}+.6c$. All three lower bounds suffice. The meridian polar cosine about $C$ increases with $t$, since radial projection about $C$ is a diffeomorphism and the axis endpoints correspond in their original order. Thus on directions about $C$ with positive $X$ component the $A$ radius is strictly larger than the $B$ radius, and the reverse holds on negative directions. At $X=c$ we have $t=t_*$. The crossing is simple, and orthogonality follows from
\[
       (F(t)\sqrt{1-t^2})'=(tF(t))'>0\qquad (t=t_*)
\]
by the choice of $L$. The two meridian tangents are reflected into each other across $X=c$. All these claims persist for sufficiently small $|\eta|$. In detail, the perturbation preserves the seam and its first jets, strict star shape is open in $C^1$, the corresponding radial functions about $C$ vary in $C^1$ by transversality, and the strict sign on each side persists by the nonzero transverse derivative at the seam and compactness off a seam collar. A fixed smaller positive bound on the volume of the symmetric difference follows from its value at zero by continuity. Both bodies are smooth balls with connected exteriors and connected common exterior, and their single difference room is parametrized by the open hemisphere and an open radial interval between the two graphs. In particular both fixed poles of the half-turn belong to the seam.

For $\eta=0$, each point of $\overline B$ has squared norm $4c^2+r^2-4crt$ with $0\le r\le F(t)$. If $t\le .9$, $F(t)\le e^{1.81}$ and the norm is strictly less than $b$. If $t\ge .9$, the squared norm is at most
\[
             \max(4c^2,4c^2+M_0^2-3.6cM_0)<(M_0-c)^2.
\]
The strict enclosure persists for all sufficiently small $|\eta|$. On the plane $Y=0$ the radial arc $f(e^{i\theta})=F(\cos\theta)$ at $\theta=0$ is unchanged. This lies in $\partial A\cap G_B\cap\partial E$ near zero. The continuation is obtained by replacing $\cos\theta$ by $(w+w^{-1})/2$, holomorphic on the punctured disk but with an essential singularity at zero.

Now $H$ of (P2) has its maximum at zero with $H(0)=\log(M_0/(M_0-c))>c/M_0>.38/17$. It vanishes for $.01\le|\theta|\le\pi$, since $\cos(.01)^n\le e^{-.01^2 n/2}<.01$ and the real profile increases. Consequently
\[
             |D|H(0)\ \ge\ \frac{H(0)}{\pi}\cot(.005)>1 ,
\]
violating (P2). This proves the claim. Along the straight imaginary-angle path from zero, $F(\cosh\tau)$ ultimately tends to zero because the highest coefficient of $\ell$ is negative. The calculation uses the whole angular boundary to avoid presuming any particular escaping path. The result is unchanged under joint positive dilations of the pair and the support ball. Only the short exposed arc and support enclosure are needed, so the exclusion also holds for arbitrary changes of both walls subject to legality and these two conditions.

## Limits

The single-valued continuation assumption of (P2) has not been proved for arbitrary physical real arcs. Even with that hypothesis there are many profiles for which the strict inequality passes. For example the positive profile $f(e^{i\theta})=\exp(\lambda\cos\theta)$ satisfies (P3) for $0<\lambda<1$. No converse, or general exclusion of a half-turn pair, follows.
