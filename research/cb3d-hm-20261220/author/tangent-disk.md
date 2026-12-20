# Tangent disks at a smooth exposed crossing

Author proof, HM. This tests the first equation alone, on a single arc of the lip. All real jets can be compatible. There is no assumption of analytic continuation through the physical wall.

## 1. Local assertion

At any $k>0$ let $D$ be the fluid side of a smooth wall $B_0$. Let a smooth surface $A_0$ end orthogonally on this wall along an open edge, lying inside $D$ on the exposed side. Suppose a nonzero smooth-up-to-wall Helmholtz solution $w$ in the connected local fluid vanishes both on $B_0$ and on $A_0$. One real solution suffices.

In every edge arc there is a smaller open arc with the following property at each of its points $O$. Use orthonormal axes $e_1$ into $D$ normal to $B_0$, $e_2$ normal to $A_0$ and $e_3$ tangent to the edge. For any real analytic curve
$$
 \gamma(t)=O+\tau t e_1+O(t^2),\quad \tau>0
$$
and fixed real vector $v$ with $v\cdot e_2\ne0$, the unique near-zero offset $u_*(t)$ taking $\gamma(t)+u_*(t)v$ onto $A_0$ for $t>0$ has a **holomorphic continuation to**
$$
             \Re(1/t)>C.                                      \tag{TD1}
$$
The constant can depend on point and curve. Throughout that disk its smooth Taylor expansion has uniform remainders $O_N(|t|^{N+1})$ after each degree $N$. In particular a flat departure remains uniformly flat even for tangential approaches. The conclusion on a smaller disk holds for every derivative by Cauchy on circles of radius proportional to $|t|^2$ and increasing the expansion order.

## 2. Continuation in the true fluid

Translate $O$ to zero. First take any smooth solution without zero constraints. For fixed $K>0$ consider complex points
$$
 X+iY=\gamma(t)+uv,\quad \Re(1/t)>C_K,\quad |u|\le K|t|^2
$$
with $X,Y$ real. The disk swept out by singularities of the three-dimensional free kernel as observation moves from $X$ to $X+iY$ is
$$
        X+\{S:S\perp Y,\ |S|\le |Y|\}.
$$
For $Y=0$ take just $X$. All its points have norm $\le C'|t|$. The greatest change of first coordinate on the disk from $X_1$ is $|Y-(Y\cdot e_1)e_1|=O_K(|t|^2)$. Thus even the closed rectangular box centered at $X$ with half-widths
$$
 |Y-(Y\cdot e_1)e_1|+2|t|^2,\quad L|t|,\quad L|t|
$$
lies in the real fluid for fixed sufficiently large $L$ and then large $C_K$. Its first coordinate exceeds the quadratic bound for the wall graph by at least $|t|^2$, using $X_1=\tau\Re t+O_K(|t|^2)$. The box contains the disk with padding at least $|t|^2$.

Use Green representation with the free kernel $e^{ik\sqrt Q}/(4\pi\sqrt Q)$ where $Q=(X+iY-P)\cdot(X+iY-P)$ at boundary source $P$, without conjugation. For $s\in[0,1]$ substitute $sY$ for $Y$ and decompose $P-X$ into axial coordinate $h$ parallel to $Y$ and perpendicular length $l$. Then
$$
 |Q_s|=\sqrt{h^2+(l-s|Y|)^2}\sqrt{h^2+(l+s|Y|)^2}
       \ge |t|^4 .
$$
The square root continues from the positive real root along the segment. The same box works throughout a neighborhood of the endpoint in complex three-space with its corresponding straight segments. Two admissible boxes give the same germ by the real formula near the common start and uniqueness along the segment. Each fixed number of source and observation derivatives costs at most a fixed inverse power of $|t|$.

These holomorphic germs have the real Taylor expansion of $w$ to every order, uniformly in this region, also after fixed observation derivatives. To see this, realize an arbitrarily long real jet of degree $j$ by an analytic Helmholtz solution on a full neighborhood. Prescribe the polynomial Taylor data of degrees $j,j-1$ for the value and normal derivative on a plane through zero. The analytic Cauchy solution matches that jet by the equation. Equivalently sum the even and odd power series in normal distance with repeated $-(\Delta_{\rm tan}+k^2)$ applied to the polynomials divided by the respective factorials. The error on the box in the function and first derivatives is $O_j(|t|^j)$ by smoothness up to the wall. Green representation absorbs a fixed polynomial loss, independent of $j$, on passing to the complex point. For the analytic comparison solution it gives its ordinary continuation. Taking $j$ sufficiently large proves the assertion. All constants through a fixed order are bounded by a fixed finite smooth norm on the real side.

## 3. Root extraction

Take a nonzero real component. It has finite vanishing order at each wall point by the frequency argument of rim-moments.md §5. In the given edge arc choose the first order $m$ of a nonzero transverse Taylor coefficient anywhere. This exists since vanishing of all transverse jets identically implies by tangential differentiation vanishing of all derivatives. Shrink to an open arc where such a coefficient is nonzero throughout. In smooth edge coordinates all lower transverse coefficients vanish identically, so the full leading homogeneous term at each point is independent of $e_3$. In the orthonormal coordinates it is a nonzero two-dimensional harmonic polynomial of degree $m$ vanishing on the wall tangent line and the inward ray $e_1$. It has simple angular zeros by the ordinary sine and cosine formula. In particular $m$ is even and
$$
 F(t,u)=w(\gamma(t)+uv),\qquad
 \partial_u F=c_0 t^{m-1}+O_K(|t|^m),\qquad c_0\ne0
$$
throughout §2. The estimate uses the real expansion of that section.

Write $P_j$ for the degree $j$ Taylor polynomial of $u_*=O(t^2)$. The real zero identity makes $F(t,P_j(t))=O(|t|^{m+j})$ throughout the disk near zero, for every fixed $j\ge2$. Indeed replacing the exact real root by $P_j$ incurs that error by the derivative estimate, and all the lower real coefficients therefore vanish. Choose $K$ larger than the absolute quadratic coefficient plus 2. On $|u|=K|t|^2$ the term $c_0t^{m-1}(u-P_2(t))$ dominates the $O(|t|^{m+2})$ error. Rouché gives a unique simple root, holomorphic by local uniqueness, equal to the prescribed real branch. The integrated derivative estimate on segments to $P_j(t)$ gives the claimed remainders after shrinking for each $j$ near zero. The uniform quadratic bound takes care of the rest of (TD1).

## 4. Physical application to (G5)

Use the first equation $T a_{\rm in}=\beta$ of ports.md with the actual field $Z$, at any fixed admissible gate.md member. Glue the negative chamber solution to $Z$ across $\Sigma$ locally up to the lip. The resulting solution on the own fluid side of $A$ has zero trace there and is smooth to this smooth wall by boundary regularity. Indeed the pieces are $H^1$ with equal traces, the weak equation holds in the open fluid by the matched derivatives, and the edge is on the Dirichlet boundary. The argument is local, so no positive chamber or return is used. Reflect this solution by $M$. It is now in $G_B$, zero on $B$ and zero on the exposed portion of $A$ inside $G_B$, since $Z$ vanishes on the original exposed portion of $B$. It is nonzero by exterior uniqueness of continuation and the nonzero plane wave. This also works with just one nonzero real projection of the Cauchy data, since every fixed real projection of $Z$ is nontrivial by its behavior at infinity. More generally for any two obstacles with equal far fields use the true field of $B$ on this chart directly.

In (G5) fix an angle $\theta$ on the selected arc and write $t=\sigma$, $s_b=-v_e+a^2t/(b^2v_e)$ for the signed sphere parameter. Put
$$
 S=t-\frac{a^2 t^2}{2b^2v_e^2},\quad
 r=a\sqrt{1+2S},\qquad
 \gamma=(aS,r\theta),\qquad v=e_x .
$$
Here $e_1=(1,\theta)/\sqrt2$ points into $G_B$ and $\gamma'(0)=a\sqrt2\,e_1$. The required offset is
$$
 u_*(t)=aS(e^{-tL}-1)+[b(1+s_b)+a](1+a r\theta_z/(100b))L,
 \qquad L=\exp[-1/(e^t-1)] .                                   \tag{TD2}
$$
It is real flat. The expression itself is holomorphic throughout (TD1) with $C$ enlarged, hence must coincide there with the root. At $1/t=C+1+i n$ the modulus of $L$ tends to $e^{-C-1/2}$ by $1/(e^t-1)=1/t-1/2+O(t)$. The coefficient in square brackets times its angular factor tends to a strictly positive number and the first term tends to zero. This violates even the uniform quadratic estimate.

Consequently **every** admissible finite (G5) fails the actual pressure equation for every aperture input. This conclusion persists under arbitrary admissible buried changes, even replacing the hidden topology, and arbitrary changes of the outer wall away from this short open collar when it remains exposed as specified above. Neither the triple limiting resonance, the small-opening estimates, nor the auxiliary symmetry $J$ is used. It upgrades the separate nonlinear obstruction in gate.md. It does not by itself treat the affine shape derivative in (10), whose wall trace is different.

As a check, replacing (TD2) by a function flat uniformly on tangent disks, e.g. $e^{-1/\sqrt t}$ on the principal branch, defeats this particular argument. Likewise a common real nodal surface in the mixed experiment must pass the local test. The contradiction is with a prescribed exposed geometry, independently of the incident spectrum as long as a nonzero projected field exists. It supplies no general exclusion of a pure incident wave.
