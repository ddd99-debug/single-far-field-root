# N426. Exclusion of every bounded angular separation at a steep pressure record

In the genuine expanding case of N424, suppose a sequence of outputs at the selected records satisfies
\[
                      |Y_j-X_j|=O(r_j),\qquad r_j=-\log|X_j| .
                                                                    \tag{1}
\]
This is impossible. The assertion includes ramified choices and does not require a gap $\lambda-1$ bounded below across different candidate obstacles. We use N422, the exact three-dimensional weight, and a wave equation on a finite interval.

## 1. The two normalized limits, without a forward price assumption

Take the angle $\xi$ of N422 and pass to a subsequence with
\[
         X_j=\xi e^{-r_j z_j},\quad z_j\to z_*,\quad
         \Re z_j=1,\qquad Y_j=\xi e^{-r_j w_j},\quad
                             w_j\to\Lambda z_*,
\]
where $\Lambda\ge\lambda>1$. Use $X(z)=\xi e^{-r_jz}$ and the same chart in the other variable. On $H=\{\Re z>1\}$ take the remote anchor limit
\[
         F(z)=\lim_j U_j^{-1} Z(X(z),T),\qquad
                      |F(z)|\le(\Re z)^{-p},\quad p=14/3 .          \tag{2}
\]
$T$ denotes a fixed remote anchor in the notation of N424. Local signs may be chosen coherently on a simply connected exhaustion; subsequences suffice. A bounded turn in the anchor circle changes the normalized value by $o(1)$ up to weight signs, uniformly for $z$ in compacta, by N424 §1: for earlier radii use the same integrable convolution tail against $L(v)$. Thus (2) bounds the limiting modulus with any anchor.

In $H^2$ use the normalized weighted limit
\[
        Z_*(z,w)=\sqrt{z-w}\,G(z,w),\qquad
        G=\lim_j \frac{ Z(X(z),X(w))}{U_j\sqrt{z-w}} .              \tag{3}
\]
Here $G$ is holomorphic **including the diagonal**. On exhausting bounded simply connected subdomains the physical difference divided by $z-w$ is holomorphic and nonzero for all sufficiently large $j$, by univalence on these charts. Its square root and a cosine determination exist by NNT42. Normality off the diagonal is N424 (2), and extends across it by the maximum principle on small circles about the diagonal. Choose a common subsequence. For each $z\in H$ there are actual outputs with $w\to\Lambda z$ by N422 (2). The cosine at a true root has bounded modulus there since both physical coordinates are bounded. Hence
\[
                           G(z,\Lambda z)=0.                       \tag{4}
\]
Only preceding radii have been used. We have no forward bound across $\Re z=1$.

First $F$ cannot vanish identically. Otherwise apply the actual Riemann formula at $(X_j,Y_j)$ from (1). The ends have a relative gap bounded below by expansion, so the uniform weighted bounds at exponent 4 from N424 §2 hold. On the first backward leg, each fixed $\tau>0$ has a scaled position in a compact subset of $H$, since its limiting real coordinate is $e^\tau$ and the bend has fixed slope. The second leg including its terminal endpoint is likewise in $H$ on fixed intervals. Their anchor data divided by $U_j$ thus tend to zero locally uniformly except at the initial backward point of the first leg. At that point use the record upper bound and uniform boundedness of $|\mathcal R'|$ on short intervals from N420 (6) and N424 §2 with the fixed relative gap. The tails are uniformly small by $p>4$. The corner term is negligible. This leaves the first terminal anchor of modulus $(1+o(1))U_j$ at a bounded true zero, impossible.

Next suppose $G\equiv0$. Take any $z\in H$ and compare $(X(z),X(w))$ for real $w$ tending to $+\infty$, **first** taking $j\to\infty$ at each fixed $w>2|z|+2$. Put $A=\sup_{H}(\Re z)^p|F(z)|\in(0,1]$. In the Riemann formula at these positions the first terminal anchor after division has limiting modulus $|F(z)|$. Its backward integral is bounded in limsup by
\[
            A(\Re z)^{-p}\,\limsup_j
                     \int e^{-p\tau}|\mathcal R'|\,d\tau .
\]
Indeed on each bounded interval the scaled anchors lie in a compact subset of $H$ with limiting real part $(\Re z)e^\tau$. The tail uses the exponent 4 bound as before. The second anchor and its integral cost $O(w^{-p})$, uniformly since the initial relative gap is bounded below independently of large $w$. The corner disappears. The first integral factor has outer limsup at most $.17$ as $w\to\infty$ by the unbounded-ratio conclusion of N424 §2 (take a diagonal sequence of sufficiently large $j$). Therefore $|F(z)|\le .17 A(\Re z)^{-p}$. Taking the supremum contradicts $A>0$. Thus (3) is nontrivial.

## 2. Exact bound on the residual potential

For any meromorphic univalent $\psi$ of the disk put
\[
 K(X,Y)=\frac{\psi'(X)\psi'(Y)}{(\psi(X)-\psi(Y))^2}
                                        -\frac{1}{(X-Y)^2}.
\]
The removable diagonal is included. Then
\[
                     |K(X,Y)|\le
                  [(1-|X|^2)(1-|Y|^2)]^{-1}.                       \tag{5}
\]
For a direct proof move $X$ to zero by a disk automorphism. The expression transforms as a mixed differential since the subtracted kernel does. In that coordinate $K(0,w)$ is, up to sign, $\sum_{l\ge1} l c_l w^{l-1}$ for the reciprocal chart of N420 §1, and $\sum l|c_l|^2\le1$. Cauchy–Schwarz gives $(1-|w|^2)^{-1}$, proving (5).

Under the scaled exponential charts the pullback of the subtracted kernel tends to $(z-w)^{-2}$ with holomorphic difference tending to zero on compact sets across the diagonal. The remainder in (5) has a subsequential holomorphic limit $D$ satisfying
\[
                        |D(z,w)|\le \frac{1}{4\Re z\,\Re w}.
\]
The physical term $h^2\,\partial_z\psi(X(z))\,\partial_w\psi(X(w))$ vanishes locally uniformly: the physical derivatives in the scaled variables tend to zero by bounded image area and univalence, as in N353 §1. This step takes a limit of the full equation. In particular, it retains the inverse-square term. On either local determination the surviving equation is
\[
               \partial_{zw} Z_*=
                 \frac14\big((z-w)^{-2}+D(z,w)\big) Z_* .           \tag{6}
\]

## 3. The finite strip energy

Take $l=(\log\Lambda)/2>0$, $z=e^{t-u}$, $w=e^{t+u}$, and $0<u\le l$, $t>l+1$. In these variables $Z_*$ solves
\[
 (\partial_t^2-\partial_u^2)Z_*=
               \left(\frac1{4\sinh^2 u}+zwD(z,w)\right)Z_* .
\]
Put $g=Z_*/\sqrt{u}$ using a fixed determination. Then $g$ is regular across $u=0$ by (3), and $g(t,l)=0$ by (4). The true equation for $g$ is
\[
 g_{tt}-g_{uu}-u^{-1}g_u=B g,\qquad
 B=zwD+\frac{1}{4\sinh^2 u}-\frac{1}{4u^2},\qquad |B|\le1/2 .
\]
Indeed $0\le u^{-2}-(\sinh u)^{-2}\le1$, since $\coth^2 u\ge u^{-2}$. The regularity and the equation give $g_u(t,0)=0$.

Uniformly on this interval $g,g_t,g_u$ are $O_l(e^{-pt})$ as $t\to\infty$. To check the diagonal carefully, in scaled variables $\zeta,\omega$ on a fixed compact neighborhood of $[e^{-l},e^l]$ in the right half-plane, (2) of N424 at $(e^t\zeta,e^t\omega)$ gives $|Z_*|\le C_l e^{-pt}$ outside a fixed small diagonal disk $|\zeta-\omega|<c_l$. For each fixed large $t$ this follows by first passing to the limit $j\to\infty$ at these arguments with a common relative gap bound independent of $t$. The bound extends after dividing by $\sqrt{\zeta-\omega}$ by the maximum principle across the disk. Cauchy on a slightly smaller neighborhood now gives the derivative estimates, since $\sqrt{(e^{-u}-e^u)/u}$ is regular with a nonzero limit on this interval and a small complex neighborhood.

Define
\[
          E(t)=\int_0^l u\big(|g_t|^2+|g_u|^2+|g|^2\big)\,du .
\]
Integration by parts gives
\[
             E'=2\Re\int_0^l u(1+B)g\overline{g_t}\,du,\qquad
                           |E'|\le\tfrac32 E .
\]
There is no boundary term: $g_t=0$ at $l$, and $u g_u\overline{g_t}$ vanishes at zero by the regularity just proved. This also handles the complex coefficient without a sign assumption. Since $E(t)=O_l(e^{-2pt})$, the differential inequality forces $E=0$ by comparison backwards from arbitrarily large time. The zero on this open real two-dimensional strip gives the holomorphic identity $G=0$ by (3) and uniqueness on open products of real intervals. This contradicts §1.

Thus every genuine small output of N424 must be in the angularly separated, physically close alternative with limiting depth ratio at most $(1.17/.83)^{1/p}$. Distinct angular windows do not supply the regular diagonal boundary used above. Nothing about them follows by replacing their two physical charts by one.
