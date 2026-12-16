# NDX57-01. Small low diameter fails in the one-sign high-record test, even with an injective low path

This is a countertest to replacing the low length by the low diameter **in the local hypotheses** of N470. It uses the exact radial Helmholtz multiplier and the exact plane in one sign. It is not an outgoing scattering pair, has no second prescribed coefficient-one sign on the same zero curve, and does not give a NO instance for N.

Fix $h=k/2>0$ in the scaled units, $x=\rho+iz$, $v=-\rho+iz$ as in N466. We exhibit a sequence of regular axisymmetric Helmholtz fields
\[
 Z_n(x,v)=\sqrt{v-x}\,e^{h(x+v)}+G_n(x,v),\qquad
 (G_n)_{xv}=\left(h^2+\frac1{4(v-x)^2}\right)G_n,
\]
where $G_n/\sqrt{v-x}$ is entire, symmetric and regular at the diagonal. There are paths on $Z_n=0$ for which, with fixed positive constants $r,R,\epsilon,c,C$ and $n\to\infty$,
\[
 \begin{gathered}
 rn^2\le |v|\le Rn^2,\qquad
   L_v=O(n^2),\quad 0<c\le L_x\le C,\quad \operatorname{diam}\{x\}=O(1/n),\\
 \log^+ |G_n(x,u)|\le C n\quad
           (|u-v|\le\epsilon n^2),\\
 \max_{\rm path}\log|\sqrt{v-x}\,e^{h(x+v)}|
                            \ \ge\ \log A_n+c n .                  \tag{1}
 \end{gathered}
\]
The disk bound holds for **all** low arguments on the path with **every** one of the high centers there, on either square-root sign. $A_n$ bounds both all the short moduli for $1\le|v|\le2$ and the product of the low path with a high access of length $O(n^2)$ from modulus 1 to the initial position. The low path is simple, the selected graph is locally regular over it. The high position may be stopped at its first maximum on the path. Thus (1) contradicts the diameter variant of N470 within these local hypotheses.

## 1. Exact separated solutions

Let $c_0=h^2/2$, $W=c_0 n x$, $T=v/(i n)$. For $j=-1,0,1$ put
\[
 \lambda_j=\frac{i h^2 n}{1+i j},\qquad \mu_j=\frac{1+i j}{i n},
                   \qquad \lambda_j\mu_j=h^2.
\]
Use $I_0(z)=\pi^{-1}\int_0^\pi\exp(z\cos\theta)\,d\theta$ and set
\[
 B_j(x,v)=\sqrt{\pi(\mu_j-\lambda_j)}\,\sqrt{v-x}\,
   e^{(\lambda_j+\mu_j)(x+v)/2}
   I_0\left((\mu_j-\lambda_j)(v-x)/2\right),\qquad
 G_n=\tfrac12 B_1+\tfrac12 B_{-1}-B_0.                              \tag{2}
\]
Choose the individual constant square roots so their products with $\sqrt{v-x}$ agree with the positive-real-part square root of $\pi(\mu_j-\lambda_j)(v-x)$ along the positive imaginary direction. In the sectors used below all three products extend from there. Integration by parts in $\theta$ yields $I_0''+z^{-1}I_0'=I_0$ with the regular even series at zero. Thus for $d=v-x$, $s=v+x$, applying $\partial_x\partial_v=\partial_s^2-\partial_d^2$ gives the displayed mixed equation for each term. The unweighted solutions have regular even radial Taylor expansions. In particular no fake zero of a radial square root away from the axis is involved.

In a fixed small sector about the positive imaginary $d$ axis, $\Re((\mu_j-\lambda_j)d)\ge c n|d|$ for all three $j$. Uniformly there for $|d|\ge1/2$,
\[
                B_j=e^{\lambda_j x+\mu_j v}
                         (1+O(1/(n|d|))).                         \tag{3}
\]
Indeed for $z=(\mu_j-\lambda_j)d/2$ the integral $e^{-z} I_0(z)$ becomes $\pi^{-1}\int_0^2 e^{-z u}/\sqrt{u(2-u)}\,du$. Replacing $(2-u)^{-1/2}$ on $[0,1]$ by $2^{-1/2}$ costs $O(|z|^{-3/2})$, and the rest and the added infinite tail are exponentially small. The leading integral is $1/\sqrt{2\pi z}$. This proves (3).

On bounded $W$, bounded imaginary parts of $T$ and $\Re T\asymp n$, divide by $e^{T+iW}$ in (2). The result is
\[
       e^{-T-iW}G_n(W/(c_0n),i nT)
                    =\cosh(W+iT)-e^{iW}+O(n^{-3}).                 \tag{4}
\]
The error is holomorphic with the same bound through fixed-order derivatives on slightly smaller fixed windows, uniformly under arbitrary real translations of $T$ in the indicated range. This follows from (3) applied with the slightly enlarged windows.

## 2. Winding on the limiting curve

For the zero set of the leading term in (4) write
\[
              \cosh L=e^{iW},\qquad T=(L-W)/i.
\]
The branch points in $W$ are the real numbers $\pi m$, $m\in\mathbb Z$. A simple circuit enclosing just 0 and $\pi$ changes a determination of $L$ by $2\pi i$ or $-2\pi i$ when the circuit is based along the ordinary interval between those points, and gives the corresponding change for any starting branch after conjugation. To check the size of the translation, along $0<W<\pi$ one can use $\Re L>0$, $0<\Im L<\pi$. This is the local inverse of $\cosh$ on the half strip over the upper half-plane. It also follows by taking the one solution $\zeta$ of $\zeta+1/\zeta=2e^{iW}$ with $|\zeta|>1$ and $\Im\zeta>0$, then $L=\log\zeta$. Its limits at 0 and $\pi$ are 0 and $i\pi$. The simple branch transpositions are $L\mapsto -L$ and $L\mapsto 2\pi i-L$ in the corresponding germs. Their product is the stated translation up to orientation. Changing the branch by $\pm L+2\pi i m$ conjugates the translations. Any homotopy in the annulus between consecutive circles centered at $\pi/2$ of radii strictly between $\pi/2$ and $3\pi/2$ has the same result for continuation relative to the endpoints.

Choose a closed radial range $[R_0,R_0+\delta]$ strictly inside $(\pi/2,3\pi/2)$, and start at $W_0=\pi/2-R_0$. Fix an initial determination and the sense of turning to have the increment $+2\pi i$. Instead of repeating the same circle $m$ times, use a spiral starting there whose radius increases linearly with the total turning angle from $R_0$ to $R_0+\delta$ in $m$ turns. The path is simple. On the lift the real part of $L$ stays bounded and its imaginary part after $l$ turns differs from $2\pi l$ by a bounded amount, uniformly in $m$. Indeed the annulus can be cut on the left-hand real radius and the branch is bounded on both banks, up to a fixed additive multiple of $2\pi i$. Also $L'$ is bounded there since $e^{2iW}\ne1$ on the compact annulus. Add an initial $2\pi i$ multiple to $L$ to start with $\Re T=r_b n+O(1)$, $r_b>0$ fixed. The whole spiral then has $|\Im T|\le C_0$ and
\[
                    \Re T=r_b n+2\pi l+O(1)
\]
during the $l$-th turn. Here $C_0$ does not depend on $r_b$ and $m$. The derivative $\partial_T(\cosh(W+iT)-e^{iW})=i\sinh L$ stays bounded away from zero.

On the fixed short circle $1\le|v|\le2$ and $|W|$ bounded, (2) gives $\log^+ |G_n|\le C_1n+O(1+\log n)$, where $C_1$ can be chosen independent of any **fixed** bound on $W$ since $x=W/(c_0 n)$. Take $r_b>C_1+2+h C_0$. From the last point on the left-hand radius append a **fixed** simple arc to $-B<0$ in the exterior of the outermost circle, avoiding all the branch points. Choose $B\notin\pi\mathbb Z$ so large that
\[
                     h(B-\operatorname{arsinh}1)>r_b+3.
\]
A small upper-half-plane detour suffices. Throughout the appended arc the additional changes of $T$ are bounded by some $C_B$. At $W=-B$ we have $|\Re L|\le\operatorname{arsinh}1$ from $|\cosh L|=1$, so $-\Im T=\Re L-\Re W\ge B-\operatorname{arsinh}1$. Now choose $m=m_n\asymp n$ so large that on the whole appended arc $\Re T-h n|\Im T|\ge c n$ for some fixed $c>0$. This holds already on the spiral by the choice of $r_b$.

## 3. Restoring the exact plane

Along this lifted path the normalized plane
\[
  e^{-T-iW}\sqrt{i nT-W/(c_0 n)}
                            \exp(h(i n T+W/(c_0 n)))
\]
has modulus $O(n e^{-c n})$. The bound with a slightly smaller $c$ holds in sufficiently small fixed complex neighborhoods, since the strict margin in $\Re T-h n|\Im T|$ persists there. Thus (4), after addition of this normalized plane, has a simple exact root $T_n(W)$ within $O(n^{-3})$ of the continued root, uniformly on the spiral and the appended arc. This follows from the uniform lower derivative and Taylor bound on the leading equation, for example by Rouché on small disks and then Cauchy on slightly smaller parameter windows. The local selections agree **along the path** since each is close to the same lifted germ. The $W$ derivative is uniformly bounded there. This produces genuine analytic zero arcs for the exact equation and exact positive sign, with no approximate matching substituted.

The low diameter is $O(1/n)$, the low length is comparable to $m_n/n$ and $L_v=O(n m_n)$. The high modulus is between two fixed positive multiples of $n^2$. All the corresponding disks of sufficiently small fixed radius $\epsilon n^2$ stay in the sector of (3). Formula (3) gives the asserted logarithmic bound $Cn$ there, for all the low points. Access $v_{\rm in}=i n T_n(W_0)$ by a radial segment from modulus 1 of direction $\arg v_{\rm in}$, joining $b=i$ by the short circle. The direction differs from the positive imaginary axis by $O(1/n)$. On the radial portion, (3) gives
$\log^+ |G_n(x,v)|\le r_b n+O(1)$ uniformly for all low points: $\Re T\le r_b n+O(1)$ and $|\Im T|$ is bounded. On the circle use the earlier short estimate. Thus one can take $A_n=\exp((r_b+1)n)$. The terminal plane has log larger than $(r_b+2)n$ for large $n$ by the choice of $B$. This proves (1).

## 4. Scope of the countertest

The solutions in (2) are regular homogeneous modes of linear exponential type in other high directions and vary with $n$. They do not realize a fixed compact-source outgoing remainder, a valid pair of simultaneous signs, or a true finite expanding correspondence. In particular analytic continuation around the displayed pair of branch points adds new logarithm levels. The simple spiral is also not asserted to be the image of a radial access of logarithmic duration $O(n)$ in a fixed uniformizing chart. Its successive turns are separated at scale $1/n^2$ in the physical low variable.

Thus the conclusion directly tested is the **one-sign local** move from small length to small diameter in N470. Merely paying the full rectangular mixed equation by endpoint distances cannot justify that move. A proof in the physical case must use additional input, for instance the actual finite active graph or the restrictions on a physical radial access.
