
# NTG. The toroidal companion is a positive axis Gram kernel

This note uses the complete actual fields, with prescribed incident plane $p=e^{ikz}$, $k>0$, the outgoing field $s$ and the conjugate incoming determination. The inner body $A$ is rotational and misses the axis. Its positive closed meridian disk $K_+$ lies strictly in $r>0$, $K_-=-\bar K_+$, $a=r+iz$, $c=-r+iz$, $E=\mathbb C\setminus(K_+\cup K_-)$. When comparing with an enclosing matched $B$, it is coaxial: the rotational derivative of the continued total in its exterior vanishes by equality on the common unbounded end, and the real boundary Cauchy uniqueness and tangency argument of R191 propagates the symmetry to $B$. The exterior contains the full real axis for every toroidal body. No such assumption is used for a disk body.

Use the same conventions as R1747 Appendix T §1. On the real positive meridian write
\[
   L=(r-u)^2+(z-h)^2,\qquad M=(r+u)^2+(z-h)^2,\qquad 0< u,\quad 0<r .
\]
The two angular cosine periods are
\[
 C_y=\left\langle\frac{\cos(k\sqrt{Q_y})}{\sqrt{Q_y}}\right\rangle,\qquad
 D_y=\frac{2}{\pi i}\int_0^{\sqrt L}
       \frac{\cos(kv)\,dv}{\sqrt{(L-v^2)(M-v^2)}} .
\]
Here $Q_y$ is the squared distance to the circle with generator $(u,h)$, and brackets are the normalized azimuthal average. The first term is used off its source circle. In $D_y$ the scaled formula $v=\sqrt L\sin\phi$ defines the value also at $L=0$.

## NTG-1. A real integral identity with no continuation through the material

For all positive radii, define $R_x(t)=\sqrt{r^2+(z-t)^2}$ and $R_y(t)=\sqrt{u^2+(h-t)^2}$. Then
\[
 K(x,y):=iD_y(x)
       =\frac1{2\pi}\int_{\mathbb R}
               \frac{\cos(k(R_x(t)-R_y(t)))}{R_x(t)R_y(t)}\,dt.         \tag{1}
\]
The formula is on the true real branch of the companion. It is **not** the angular average of the physical cosine kernel.

Put $v=R_x-R_y$. Simple expansion gives
\[
     (L-v^2)(M-v^2)=4\big((t-z)R_y-(t-h)R_x\big)^2 .
\]
The difference of the distances has magnitude at most $\sqrt L$. Its derivative vanishes just when $(t-z)/r=(t-h)/u$, since $s/\sqrt{1+s^2}$ is strictly increasing. If $r\ne u$, there is one turning point, at which the magnitude is $\sqrt L$, because the two vectors to the axis point have the same direction. The two end values of $v$ are $z-h,h-z$. Thus for almost every $v_0\in(0,\sqrt L)$ there are exactly two preimages of $|v|=v_0$ counting the two signs. If $r=u$ and $z\ne h$, the function is strictly monotone between opposite endpoint values of magnitude $\sqrt L$, with the same two-preimage assertion. On each open monotone piece
\[
                 \frac{|dt|}{R_x R_y}
                   =\frac{2|dv|}{\sqrt{(L-v^2)(M-v^2)}} .
\]
Evenness of the cosine proves (1). At coincidence its right side is $1/(2r)$, agreeing with the scaled left side.

The scaled integral also proves that $K$ is real analytic in $(r,z)$ for $r>0$ for every fixed $(u,h)$, locally uniformly over compact source sets away from $u=0$. Indeed $M-L\sin^2\phi\ge4ru>0$ and the numerator is entire in $L$. In particular a compact superposition of the companion continues across every positive-radius source point. Formula (1) expresses it as a sum of products of the ordinary axial traces of the sine and cosine kernels. Each product uses $R_x$ and $R_y$ with the **same** real axial $t$.

For any complex finite signed meridian measure $\mu$ supported in a compact positive-radius set, let
\[
          v_\mu^\pm(t)=\int \frac{e^{\pm ikR_y(t)}}{R_y(t)}\,d\mu(y),
        \qquad K_\mu(x)=\int K(x,y)\,d\mu(y).
\]
These traces are in $L^2(\mathbb R)$ and smooth on the whole line. Both have the bound $C/(1+|t|)$ by compactness and separation from the axis. By Fubini and (1),
\[
 \int K_\mu(x)\,d\overline{\sigma}(x)
    =\frac1{4\pi}\int_\mathbb R
         \big(v_\mu^+\overline{v_\sigma^+}
             +v_\mu^-\overline{v_\sigma^-}\big)\,dt.                  \tag{2}
\]
In particular $K$ is positive semidefinite, with no definite sign claimed for the pointwise cosine integrand. Both traces, not just one, enter the form.

## NTG-2. Strict positivity for actual toroidal data

For a toroidal sound-soft body $D$ let $\mu_D$ be the measure of its physical scattered single layer, including the factor $1/(4\pi)$ and the azimuthal surface measure. With normal pointing from the material to the fluid, this is $-2\pi u\,q_D\,ds/(4\pi)$ for $q_D=\partial_\nu U_D$. Indeed the scattered field extended inside by $-p$ is continuous, its derivative jump is $q_D$, and its distributional negative Helmholtz defect is $-q_D$ times surface measure. Whole-space outgoing uniqueness gives the stated single layer. We use the actual field of coefficient one.

The angular frame $C,D$ can equivalently be obtained with this boundary density or with a smooth interior source as in R1747. For clarity, the $C$ contribution agrees on the exterior since a compactly supported change of extension changes the defect by the Helmholtz operator applied to a compact distribution. The entire sine term is unchanged by integration by parts. For the companion $iD$ there is also the direct comparison (2), or (1) for pointwise equality: the two extensions agree along the entire real axis, so the outgoing potentials agree there; their incoming counterparts with the same density differences agree there as well by the unchanged sine integral. Thus the companion used below is exactly the actual $D$ of Appendix T.

The axial trace $v_{\mu_D}^+$ is not identically zero. Otherwise $s_D$ would vanish to all radial orders in an open free axial tube: writing the analytic regular field as $\sum b_j(z)r^{2j}$ the axisymmetric equation gives
\[
             4(j+1)^2 b_{j+1}=-(\partial_z^2+k^2)b_j .
\]
Starting with $b_0=0$ gives vanishing on an open set and then on the connected exterior. This contradicts the nonvanishing plane on the complete wall. Hence
\[
                       \int K_{\mu_D}\,d\overline{\mu_D}>0.           \tag{3}
\]

If $A,B$ are a true strictly nested match and **both** are toroidal, the outgoing scattered traces coincide on the whole axis by Rellich and connectedness of the exterior of $B$. Their companion incoming traces with the same respective densities coincide too. Indeed the difference of the two zero-interior-extended totals is compactly supported and gives the defect difference for the scattered layers; the free sine kernel is entire and annihilates that difference. Consequently
\[
 \int_{\Gamma_B^+}K_{\mu_A}\,d\overline{\mu_B}
       =\frac1{4\pi}\int_\mathbb R
                 \big(|v_{\mu_A}^+|^2+|v_{\mu_A}^-|^2\big)\,dt>0.      \tag{4}
\]
In particular the companion of $A$ cannot vanish on the full positive wall of $B$. This conclusion is independent of shell multiplicity and does not assume a global phase. It uses $B$ toroidal in the comparison of the traces on the complete line.

## NTG-3. Uniqueness of the actual exterior marking on a physical outer zero germ

Put $H$ equal to the two prescribed planes plus the entire signed sine corrections, and $C,D$ equal to the two angular cosine periods integrated respectively against $\mu_A$ and its conjugate in the two entries. Thus $H+C$ is the actual pair at a positive real meridian point in the fluid on the original determination. The $D$ in the second entry uses the very same cycle as the first entry. In particular at real points
\[
             C_2=\overline{C_1},\qquad D_2=-\overline{D_1}.
\]
This minus sign is forced by $1/i$ in the actual companion, not by a different choice of the second incident wave.

**Claim.** On any nonempty regular real open arc of the outer physical wall of a match, away from the signed axis, the only constant real pair $(n,m)$ for which $H+n C+m D$ vanishes in both entries is $(1,0)$. On the negative signed side use its reflected physical frame. No integrality of $n,m$ is needed here.

Subtract the actual equation. Conjugating the second entry separates $(n-1)C_1=0$ and $mD_1=0$. The first period cannot vanish identically there since then $H=0$ on a common complex zero arc, impossible for the actual prescribed plane by NAG-04. To pass from a real arc to a complex zero germ, note that the outer wall is a smooth zero arc of the true analytic field continued from $A$ across it. The planar harmonic leading-term argument of N99 gives an analytic graph; it also gives the even analytic pole graph when needed. Thus $n=1$.

Suppose $m\ne0$. By NTG-1 the companion is real analytic everywhere on the positive meridian. The complete positive generating curve of $B$ is connected and analytic by N99, so vanishing extends along the whole positive arc. If $B$ is toroidal this contradicts (4). If $B$ meets the axis, continue to a pole $z=z_0$, with the wall given by an even analytic graph $z=z(r)$ near zero. For the source support away from the axis, $L,M$ in this formula approach a common positive limit, uniformly in the sources, and $M-L=4ru$ has a simple zero in $r$. The local angular monodromy around this collision fixes the physical $C$ and adds $\pm2 C$ to $D$. For example one may first move $r$ down the positive real arc, where the same two real periods are used, then take a small complex circuit about zero. The doubled-arc basis in R1747 Appendix T has unit intersection; the relative motion of the two colliding endpoints is a full turn, hence a squared twist adding twice the short cycle. Equivalently the logarithm in the scaled formula for $D$ has coefficient a nonzero constant multiple of $C$, as follows by shrinking the two analytic endpoint contours or the elementary hypergeometric calculation of N129 §1. The sign and multiplier are common to all sources by the fixed real interval orientation. Taking compactly supported sources allows continuation under the integral. Vanishing of the two entries of $D$ on the wall germ would then force vanishing of $C$ on the same germ, already excluded. This proves the claim for both topologies of $B$.

The same reasoning excludes two distinct marks at any common projected exterior zero germ continued from the physical wall of $B$ **through the exterior product**, avoiding the moving diagonal. Indeed the difference of the two candidate real linear combinations continues with the true two-period monodromy of R1747 and the coefficient matrix remains invertible. Continuing the relation back along the prescribed projected path to the real arc contradicts the claim. This strengthens the cyclic restriction of NAG-05 on this physical component: any such loop has to fix the actual cosine vector, not merely preserve an unspecified line. It does not assert that every history passing through interior sheets rejoins that same projected exterior zero component.

If the actual inner wall is itself analytic on its entire connected positive meridian, (3) gives the analogous conclusion there in any through-continued frame. We have not inferred propagation of a zero across a nonanalytic piece of $A$.

These arguments distinguish the physical plane at the step excluding a common zero arc of $H$. The Gram identity itself is a kernel identity and would remain valid for other illuminations. Neither it nor the uniqueness of a mark at a physical arc by itself excludes a second wall.
