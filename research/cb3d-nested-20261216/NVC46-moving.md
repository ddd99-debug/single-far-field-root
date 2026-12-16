# NVC46-1. A chart lower bound for the true derivative and a moving-aperture exclusion

Use NEN45-7 under the actual degree-two one-sheet axial assumptions with one persistent compact companion, a cleared straight real-axis approach and the same-side joint image. Suppose the finite chart limit is $\Lambda\in(1,\infty)$, with no limiting *physical* opening assumed. Use oriented physical coordinates $x,y>0$ measured from the missing endpoint, and disk coordinates $r,q\in(0,1)$ as there.

## 1. Dilations of the physical chart

Set $w=(1-r)/(1+r)$ and let $X(w)>0$ be the inverse physical chart on this real radius. Let $W(w)=(1-q)/(1+q)$ for the actual other position. On sufficiently small sectors the joint determination is holomorphic by root separation. In fact for any $w_n\downarrow0$ the following holds on compact subsets of $\Re z>0$:
\[
      W(w_n z)/w_n\longrightarrow\Lambda z .
\]
To see this, the bounded symmetric disk-root coefficients have normal limits there. One limiting root is the unit endpoint along the real interval, thus identically that endpoint. The other stays interior by the persistent compact companion at the start and the maximum principle. On each compact connected test set, for large $n$ the joint label is therefore separated. The scaled $W$ have positive real part and value at one tending to $\Lambda$; they are normal by Schwarz–Pick, and on the positive axis the real limit NEN45-7 identifies them. In particular the real derivative $W'(w)\to\Lambda$.

After a subsequence
\[
                  X(w_n z)/X(w_n)\longrightarrow B(z)
\]
on the same half-plane. Use local univalence away from the chart pole at 1 and the upper and lower logarithmic derivative bounds of NEN45-7 at the real center, followed by distortion on compact exhaustions. The limit is univalent and real, $B(1)=1$ and $B'(s)>0$ on $s>0$. The bounds on logarithmic derivatives persist on the whole positive ray, giving limits zero at zero and infinity at infinity. The scaled physical joint graph is
\[
             y=R(x)=B(\Lambda B^{-1}(x)).
\]
It is real analytic, strictly increasing, and $R(x)/x$ stays between fixed constants greater than one and finite. Moreover
\[
                    \frac1\Lambda\le R'(x)\le\Lambda.                 \tag{1}
\]
Indeed $b(u)=B(\sqrt u)$ on the upper half-plane takes values in that half-plane, by conjugation, univalence and the positive real derivative of $B$. It extends across the positive real axis with positive values. The positive half-plane representation gives
\[
           b'(u)=c+\int_{[0,\infty)}(u+t)^{-2}d\mu(t),\qquad c\ge0,\quad\mu\ge0 .
\]
For clarity this representation follows by transporting the Poisson representation for the positive harmonic imaginary part to the half-plane (the point at infinity contributes $c\Im u$). The representing boundary measure vanishes on the positive axis by analytic reality there. Taking the normal derivative at a positive real $u$ gives the displayed formula by domination away from the support. Hence $b'$ is decreasing and $u^2b'$ increasing. Substitution of $R'=\Lambda^2 b'(\Lambda^2 u)/b'(u)$ proves (1).

There is another bound when the scaled domains contain the right half-plane, for example if the endpoint is a supporting point perpendicular to the ray. More precisely it suffices that every compact subset of the open right half-plane be contained in the scaled physical domains for all sufficiently late centers. Then
\[
                        R'(x)\ge R(x)/(2x).                         \tag{2}
\]
In fact the direct normalized charts are holomorphic into the right half-plane on each such compact with buffers and equal one at the center. Their limit supplies an inverse $B^{-1}$ on the half-plane, by normality and the local identity at one. Schwarz–Pick there gives $s B'(s)/B(s)\ge1$. Conversely $u b'(u)\le b(u)$ by concavity and $b(0+)=0$, so $s B'(s)/B(s)\le2$ for the inverse physical chart even without the supporting condition. Apply these inequalities in the derivative of $R$.

## 2. Strict differentiated kernel

Let $F(x)$ be the real two-quadrature limiting trace under the same scaling $x\mapsto X(w_n)x$. The Abel extraction in N333 and the real compact profile relation use only local convergence of the chart graphs and $1<R(x)/x<\infty$ on compact subintervals. Thus for each scalar coordinate $f$ and every $x>0$,
\[
     0=Z_f(x,y)=-\int_0^\infty K(t)\frac d{dt}f(x+(y-x)t)\,dt,
                           \qquad y=R(x),
\]
where $K=F_0(t)$ for $t<1$, $K=t^{-1/2} F_0(1/t)$ for $t>1$ and $F_0(t)=\sum_{j\ge0}[\binom{2j}{j}/4^j]^2 t^j$. Equivalently this is (1) in NEN45-3 in physical variables. Constants lie in the kernel. The calculation also works for scaled, locally smooth normalized pairs for which these integrals converge with derivatives, for example with derivatives of polynomial growth in log time.

At a given $x,y$, let $g$ be any fixed real affine combination vanishing at $y$ with $g'(y)=0$. With $l=y-x$, $Q=R'(x)$ the ordinary integration by parts formulas are
\[
 \begin{split}
 0&=g(x)+\int_0^\infty K'(t)g(x+lt)\,dt ,\\
 -l\,\partial_y Z_g&=\int_0^\infty (tK')'g(x+lt)\,dt ,\\
 l\,g'(x)&=g(x)/4+\int_0^\infty
        \big((1+(Q-1)t)K'\big)'g(x+lt)\,dt .
 \end{split}                                                        \tag{3}
\]
For the last line differentiate the joint zero keeping this combination fixed. The order-two zero makes all singular integrations legitimate, and the tails follow from the kernel decay and the log derivative bounds. These formulas hold with genuine variable velocity, not a frozen value of $y/x$ used as velocity.

Subtract $\mu$ times the first equation from the last. The interior coefficient of $g$ becomes
\[
          L_{Q,\mu}=((1-t)K')'+Q(tK')'-\mu K' .
\]
For $t<1$ its term of order $t^n$ is
\[
     d_n\{1/[4(n+2)]+Q(n+1)-\mu\},\quad
         d_n=(n+1)[\tbinom{2n+2}{n+1}/4^{n+1}]^2 .
\]
For $t>1$ its term of order $t^{-n-3/2}$ is
\[
     e_n\{1/[4(n-1/2)]+Q(n+1/2)+\mu\},\quad
          e_n=(n+1/2)[\tbinom{2n}n/4^n]^2 .
\]
Both identities follow by the ratio of consecutive central binomial coefficients, including $n=0$. In particular $(tK')'>0$ on both intervals. If $Q\ge1/2$, taking $\mu=1/4$ makes $L_{Q,\mu}$ strictly positive and kills the atom at $x$. If $Q\ge1/4$, $\mu=(1-Q)/2$ makes the interior kernel strictly positive, though the atom can then be negative. Consequently for any nonconstant $g\ge0$ as above,
\[
 \partial_y Z_g<0,\qquad
 Q\ge1/2\ \Longrightarrow\ g'(x)>0,\qquad
 Q\ge1/4\ \Longrightarrow\ (g(x),g'(x))\ne(0,0).                    \tag{4}
\]

## 3. Consequence for an exposed compact arc

Suppose the range of $F$ is on the graph of a differentiable strictly convex or strictly concave real function of one fixed real coordinate $f$. This refers to the graph on the whole scaled range. If $1<\Lambda\le2$ or the supporting condition of (2) holds, the trace is constant. Indeed for convex $\psi$ apply (4) to
\[
       g(z)=\psi(f(z))-\psi(f(y))-\psi'(f(y))(f(z)-f(y)).
\]
It is the needed affine combination and has a zero of order at least two by analyticity of the actual combination and nonnegativity. Strict convexity makes $g'(x)>0$ equivalent to
\[
                         f'(x)\,(f(x)-f(R(x)))>0 .
\]
If $f$ were nonconstant this would hold at every point. Thus $f'$ never vanishes and $f$ is strictly monotone, contradicting $R(x)>x$. Negation gives the concave case. This includes the pair $f,f^2$ in the direct plan without any fixed physical aperture. More generally $1<\Lambda\le4$ rules out a point $f(x)=f(R(x))$ for nonconstant such pairs by (4), so the difference must have fixed sign. The conclusion for nonconstant pairs is a conditional one. No global convexity of the actual compact profile is given by N323. A limiting trace may be constant without resolving the original geometry.

The atom obstruction in the direct calculation is real. No scalar $\mu$ can give a nonnegative atom and nonnegative far end when $Q<1/2$, since these require $\mu\le1/4$ and $\mu\ge(1-Q)/2$. The Pick estimates proved above do not give that missing lower bound for all $\Lambda$. Neither extra supporting geometry nor the finite chart threshold can be imposed on all obstacles.
