# A full-tail lower bound by a complex ray on the far side

HM author proof. Use the notation of ports.md with $k=1$, FF4, $d=e_3$. On (G) for every fixed $b>0$ we prove
$$
 \boxed{\ \inf_{\|a\|_{L^2(I)}\le M_0}\|\beta-Ta\|_{L^2(\Sigma)}
       \ \ge\ \exp[-C(1+\log(2+M_0))^2]\ }\qquad(M_0\ge0).
 \tag{D}
$$
No spectral gap enters. The constants are geometric. In particular arbitrary completion of the positive chamber cannot realize the prescribed plane with that outer and negative geometry. We give the more general sufficient hypotheses below. This is an estimate on the **first** equation with no return condition. The complex escape argument in HT/author/roots-arc.md used two conjugate phases on a zero arc to rule out a match. Here the load on a cut is unknown and has a budget. A rotated evaluation, after removing the outgoing phase, detects the plane at a distance $O(\log(2+M_0))$ in the axial complex coordinate of escape. Real interpolation and harmonic measure compare this to the entire pressure error. No claim about all analytic faces is made.

## 1. A source separated from the back patch

Assume that $\{x<-d_0\}$ for some $d_0>0$ misses $\bar A$ and that $I$ is at $x=0$. Take $d_1>d_0$ and a smooth cutoff $\chi$ equal to one at $x\le-d_1$ and zero at $x\ge-d_0$. In (G) one may use $d_0=0.05b$, $d_1=0.08b$. Write $r_0=\beta-Ta$, $D=\|r_0\|_2$ and $N=2+M_0$. Form the global field
$$
 W=\widetilde Z+\widetilde{\chi w_-}.
$$
The tildes denote zero extensions. The second piece vanishes near the aperture. Both are locally $H^1$ and $W-p$ is outgoing. In the half-space $x<-d_1$ the only source of $\Delta+1$ is $r_0$ on $\Sigma$ by the normal conventions in ports.md. Thus
$$
 S=(\Delta+1)W-\chi r_0\,dS_\Sigma
$$
is supported in a fixed compact set $K\subset\{x\ge-d_1\}$ and $\|S\|_{H^{-1}(\mathbb R^3)}\le C N$. Use the local $H^1$ estimates, trace duality and a fixed cutoff for the common support. With $\Phi(X)=e^{i|X|}/(4\pi|X|)$, put
$$
 F=p-\Phi*S=W+\Phi*(\chi r_0\,dS_\Sigma).
 \tag{D1}
$$
The sign follows from $(\Delta+1)\Phi=-\delta_0$ and entire outgoing uniqueness. This $F$ denotes a local field, not an FF4 amplitude.

Let $\mathcal P\Subset\Sigma\cap\{x<-d_1\}$ be a smooth open patch around the back pole. $W$ has trace zero there. The integral operator with kernel $C/|X-Y|$ on the compact face is $L^2$ bounded by the two Schur integrals, finite by bounded area ratios. The trace formula follows first for smooth densities by direct integration and then by continuity (the single layer is locally $H^1$ bounded for $L^2$ densities, by cutting off its fundamental solution and using the Fourier estimate $O((1+|\xi|^2)^{-1})$ for the cut kernel). Thus $\|F\|_{L^2(\mathcal P)}\le CD$. On each smaller patch all first derivatives of $F$ are bounded by $CN$ by separation from $K$. If $D<1$, a surface disk of radius a small constant times $|F(X)|/N$ gives
$$
 \sup_{\mathcal P'}|F|\le C\sqrt{ND}\qquad (\mathcal P'\Subset\mathcal P).
 \tag{D2}
$$

## 2. The outgoing branch

Use the complex curve
$$
 \gamma(t)=(-w(t),0,-ibt),\qquad
 w(t)=b\tau s(1/2-s+2sL(s)),\quad
 s=1/4+\sqrt{1+t^2}.
$$
Here $L(s)$ on the positive axis is continued using the cube root positive there. An imaginary segment through zero gives actual points of $\mathcal P'$ by (G). Along the positive real axis
$$
 \Re w(t)>d_1+|\Im u(t)|=d_1+bt.
 \tag{D3}
$$
Indeed $L(s)\ge1$, so $w(t)/b\ge\tau(1+t^2+\sqrt{1+t^2}+3/16)$, and the quadratic with the square root replaced by one already exceeds $0.08+t$.

For $X=(-w,u)$ with $\Re w>d_1+|\Im u|$, no squared distance $(X-Y)\cdot(X-Y)$ to a real $Y\in K$ is on the nonpositive real axis. To see this, write $X-Y=A+iB$. If $A\cdot B=0$ and $|A|\le|B|$, then $|A_x|\le |B_u|$, by orthogonal projection onto $B^\perp$ (also trivial for $B=0$). This is impossible. The principal roots give the outgoing holomorphic continuation from real points. Compact subarcs have the same estimates for source derivatives in a small neighborhood of $K$.

On the sector $t=T+\zeta$, $|\arg\zeta|\le\pi/4$, $T$ sufficiently large, use the same square root with $\sqrt{1+t^2}=t+O(1/t)$. Uniformly there,
$$
 w(t)=c_2 t^2-c_{5/3}t^{5/3}+O(|t|^{4/3}+|t|),\qquad c_2,c_{5/3}>0 .
$$

Using the boundary of the unmodified sector for (D3) would be unjustified. Instead take $h=\sqrt{w(t)/c_2}$ with $h\sim t$. The expansion holds also for $|\arg t|\le\pi/3$ at large modulus with the branches chosen above, and $h=t+O(|t|^{2/3})$. For large $|h|$ with $|\arg h|\le\pi/4$, the equation for $t$ has one simple root in the disk of radius $C|h|^{2/3}$ about $h$, by Rouché on that disk with $C$ sufficiently large. The estimate on the root with a smaller constant and uniqueness make it a holomorphic inverse throughout an open neighborhood of this closed truncated sector. It is real positive on the large positive axis. Now set
$$
 h=T+\sqrt{\lambda},\qquad \Re\lambda\ge0 .
$$
Then $\Re w=c_2(T^2+2T\Re\sqrt{\lambda}+\Re\lambda)$ and $|t|\le2|h|$. Increasing the fixed $T$ makes (D3) valid on this entire image with a fixed buffer. There $|w|\asymp |h|^2$, $|u|\le C|h|$. For real $Y$ near $K$ the distance root has the uniform expansion
$$
 R_Y=w+Y_x+O(1),\qquad |\nabla_Y R_Y|\le C.
$$
Indeed the binomial expansion about $w+Y_x$ has relative squared correction $O(1/|h|^2)$ and gives the positive-real-part branch. The imaginary increment from $w$ is bounded. Multiplication by $e^{-iw}$ removes the common outgoing exponential from the layer. Hence
$$
 G(\lambda)=e^{-iw} F(\gamma(t(h)))=
            \exp(-iw+bt(h))+O(N/|h|^2).
 \tag{D4}
$$
This uses the $H^{-1}$ bound by testing with the kernel times a fixed cutoff equal to one near $K$, including first source derivatives. The cutoff fits by the uniform buffer.

## 3. Propagation with costs on both sides

For $0<D<1$, (D2) on the imaginary segment propagates to
$$
 |G|\le C N D^\alpha \quad (|\lambda|=1,\ \Re\lambda\ge0)
 \tag{D5}
$$
with some $\alpha>0$ independent of $a$ and $M_0$. In detail the first bounds are on a diameter of a small complex $t$ disk, where the global bound is $CN$ by separation. Apply the subharmonic maximum inequality in the positive half-disk. The harmonic measure of the diameter has a strictly positive minimum on a smaller interior disk. Propagate that power estimate down the compact path to $t(T+1)$ and over the semicircle by finitely many overlapping disks with outer radii contained in the strict separation region. In each step the three-circle estimate from a quarter radius to a half radius costs a factor $1/2$ on the exponent. The same argument at $D=0$ gives exact vanishing by analytic continuation.

Take $\lambda_*=\rho e^{i\pi/4}$, $\rho=C_*(1+\log N)$. Choose $C_*$ sufficiently large. At that point $\Im w\ge c_2\rho/\sqrt2$, so (D4) gives $|G(\lambda_*)|\ge1$. On the entire closed right half-annulus $1\le|\lambda|\le 2\rho$, $\log|G|\le B=C'(1+\rho)$ by (D4). Compare it with
$$
 B+\alpha \log D\,\Re(1/\lambda-\lambda/(4\rho^2)).
$$
This harmonic majorant works on the inner semicircle by (D5), since the real factor is at most one. It is $B$ on the remaining boundary. Its value at $\lambda_*$ is $B+3\alpha\log D/(4\sqrt2\rho)$. The maximum principle proves (D), including the contradiction for $D=0$.

For every integer $j\ge1$ apply the positive-root formula of ports.md with $M_0=j$. Normalize $\psi_j=(\beta-Ta_j)/D_j$. These whole-face tests are specified by the actual $\beta,T$ and the radius, with all singular terms retained. They satisfy
$$
 \Re\langle\beta,\psi_j\rangle-j\|T^*\psi_j\|\ge
     \exp[-C(1+\log(2+j))^2].
$$
In particular the ratios in (5) are unbounded. This conclusion uses the real physical origin of $\beta$. Density alone was compatible with either answer. In the absence of a unit plane the growth in (D4) is unavailable. An auxiliary illumination requires control of the **entire** continued incident field before this argument could be used.

## 4. Range of the calculation

The same proof only needs a source-separated face patch, a holomorphic arc reached from it in the strict tube, and an end with $w=c_2 h^2$ and $|u|\le C|h|$ for $h=T+\sqrt{\lambda}$. The plane contribution $bt$ can then be replaced by $i d\cdot(0,u)$ for any unit $d$ tangent to the mirror. The end comparison still holds since the exponent correction is $O(|h|)$. One may change the outer rim, the inner rim or the annular graph while retaining these hypotheses. In the non-mirror two-room setting of R252 the same calculation on **one** own side uses $W=\tilde Z+\widetilde{\chi e_A}$, and $\beta-\partial_n e_A$ on all exposed B faces separated from A. Replace $M_0$ by the $H^1$ norm of the actual chamber combination. No conclusion about a nested pair without a suitable arc follows. A source-free tube is substantive. A local analytic parametrization need not have such an end or even admit continuation to large parameter. The test does not apply automatically after changing the far side.
