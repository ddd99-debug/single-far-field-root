Run_id: 20261221T033721Z_1a8a8dc7b3b7. Statement: A legal material $A$ in $\mathbb R^3$ is a bounded nonempty path-connected open set with compact connected embedded one-sided smooth ($C^\infty$) complete boundary and connected exterior $G_A=\mathbb R^3\setminus\overline A$. Every compared material is legal. Use any fixed real wave number $K>0$ and unit direction $d$, the single incident wave $e^{iK d\cdot X}$ of coefficient one and the outgoing far field normalized by $e^{iK|X|}/(4\pi|X|)$. Use fluid-side jets only. In the special mirror formulation assume $P$ is on the fixed plane of $M$ and $Md=d$.

Let $P$ be an exposed transverse intersection of two smooth sound-soft walls with local common open fluid contained in the unbounded component $E$. Translate $P$ to zero. The tangent common wedge has opening $2\delta\in(0,\pi)$ and a unit bisector $e$ in the plane orthogonal to the edge. Set $\alpha=\pi/(2\delta)$. Assume for each wall that its graph $h$ over its tangent plane in inward-to-fluid coordinates satisfies, for some fixed $C,r_0>0$,
$$
 |h(Y)-T_{N-1}h(Y)|\le C^{N+1}
       [N!\,(\log(e_0+N))^N]^{1/\alpha}|Y|^N,
 \qquad |Y|<r_0,\quad N=1,2,\ldots.                       \tag{A1}
$$
Here $e_0=\exp(1)$, $T$ denotes the Taylor polynomial at the origin, and $h(0)=0,\nabla h(0)=0$. The constants for the two walls need not agree. Let $U_A,U_B$ be the **actual** totals for the same unit incident plane, fixed real $K>0$, homogeneous Dirichlet data and Sommerfeld scattering. For a fixed $|\eta|=1$ write $V=\Re(\eta U_A)-\Re(\eta U_B)$ in $E$.

Complete complex far fields agree if and only if the Cartesian jet of $V$ vanishes to every order at $P$. In the forward direction no (A1) is needed.

In the mirror case the criterion is the vanishing of all rows (A2) of the proof for one fixed phase.
. Proof:
# theorem thm:one-real-jet-at-the-logarithmic-threshold

## statement
A legal material $A$ in $\mathbb R^3$ is a bounded nonempty path-connected open set with compact connected embedded one-sided smooth ($C^\infty$) complete boundary and connected exterior $G_A=\mathbb R^3\setminus\overline A$. Every compared material is legal. Use any fixed real wave number $K>0$ and unit direction $d$, the single incident wave $e^{iK d\cdot X}$ of coefficient one and the outgoing far field normalized by $e^{iK|X|}/(4\pi|X|)$. Use fluid-side jets only. In the special mirror formulation assume $P$ is on the fixed plane of $M$ and $Md=d$.

Let $P$ be an exposed transverse intersection of two smooth sound-soft walls with local common open fluid contained in the unbounded component $E$. Translate $P$ to zero. The tangent common wedge has opening $2\delta\in(0,\pi)$ and a unit bisector $e$ in the plane orthogonal to the edge. Set $\alpha=\pi/(2\delta)$. Assume for each wall that its graph $h$ over its tangent plane in inward-to-fluid coordinates satisfies, for some fixed $C,r_0>0$,
$$
 |h(Y)-T_{N-1}h(Y)|\le C^{N+1}
       [N!\,(\log(e_0+N))^N]^{1/\alpha}|Y|^N,
 \qquad |Y|<r_0,\quad N=1,2,\ldots.                       \tag{A1}
$$
Here $e_0=\exp(1)$, $T$ denotes the Taylor polynomial at the origin, and $h(0)=0,\nabla h(0)=0$. The constants for the two walls need not agree. Let $U_A,U_B$ be the **actual** totals for the same unit incident plane, fixed real $K>0$, homogeneous Dirichlet data and Sommerfeld scattering. For a fixed $|\eta|=1$ write $V=\Re(\eta U_A)-\Re(\eta U_B)$ in $E$.

Complete complex far fields agree if and only if the Cartesian jet of $V$ vanishes to every order at $P$. In the forward direction no (A1) is needed.

In the mirror case the criterion is the vanishing of all rows (A2) of the proof for one fixed phase.

## proof
# A real projected jet at the exact sector threshold

MT author manuscript. One physical Helmholtz experiment, not a claim of general CB uniqueness or a construction of equal traces. The historical input was HT spectrum-endpoint.md II. For the first estimate I use the cap idea in HT spectrum-germ.md §§2–4, spectrum-room.md §2, with details included here. I replace the large Carleman estimate by one complex line and fixed transverse derivatives. This proof does not use the factor-of-two improvement of HT I for a room with a controlled wall.

## 1. Statement and physical role

Let $P$ be an exposed transverse intersection of two smooth sound-soft walls with local common open fluid contained in the unbounded component $E$. Translate $P$ to zero. The tangent common wedge has opening $2\delta\in(0,\pi)$ and a unit bisector $e$ in the plane orthogonal to the edge. Set $\alpha=\pi/(2\delta)$. Assume for each wall that its graph $h$ over its tangent plane in inward-to-fluid coordinates satisfies, for some fixed $C,r_0>0$,
$$
 |h(Y)-T_{N-1}h(Y)|\le C^{N+1}
       [N!\,(\log(e_0+N))^N]^{1/\alpha}|Y|^N,
 \qquad |Y|<r_0,\quad N=1,2,\ldots.                       \tag{A1}
$$
Here $e_0=\exp(1)$, $T$ denotes the Taylor polynomial at the origin, and $h(0)=0,\nabla h(0)=0$. The constants for the two walls need not agree. Let $U_A,U_B$ be the **actual** totals for the same unit incident plane, fixed real $K>0$, homogeneous Dirichlet data and Sommerfeld scattering. For a fixed $|\eta|=1$ write $V=\Re(\eta U_A)-\Re(\eta U_B)$ in $E$.

**Claim.** Complete complex far fields agree if and only if the Cartesian jet of $V$ vanishes to every order at $P$. In the forward direction no (A1) is needed.

For the mirror $M$ in the question let $B=MA$, with $M$ preserving the incident plane. In coordinates $(x,t,s)$ centered at $P$ with $x$ the mirror normal, $t$ the bisector and $s$ tangent to the seam, the same criterion is
$$
 J_{ab}=\partial_t^a\partial_s^b\partial_x\Re(\eta U_A)(0)=0
                        \quad(a,b\ge0).                   \tag{A2}
$$
Indeed covariance gives $U_B=U_A\circ M$ on its own exterior. All even-$x$ derivatives of $V$ vanish at $P$, and every odd-$x$ jet is obtained from the jet of $2\partial_x\Re(\eta U_A)$ by applying powers of $-\partial_t^2-\partial_s^2-K^2$. Boundary jets here exist by smooth Dirichlet regularity of the two individual fluids. The argument uses the open common wedge only. No identity in hidden fluid has been used. When $2\delta=\pi/2$ the exponent is $\alpha=2$.

## 2. Approximate analytic caps for the real projections

Work first on just one true own side with scalar field $u=\Re(\eta U_D)$, $D=A$ or $B$. Take $n_j=2^j$ and
$$
 r_j=\epsilon[n_j\log(e_0+n_j)]^{-1/\alpha}
$$
for a sufficiently small constant $\epsilon$. Consecutive ratios $r_{j+1}/r_j$ are bounded below by a positive constant and above by a constant smaller than one. With $h_j=T_{n_j-1}h$, one has
$$
 \sup_{|Y|\le r_j,\ Y\text{ real}}|h-h_j|\le C_1 e^{-c n_j},\qquad
 |h_j(Y)|\le C_1|Y|^2 \quad(|Y|\le 4r_j,\ Y\in\mathbb C^2).       \tag{A3}
$$
For the first inequality apply (A1) and $n_j!\le n_j^{n_j}$. For the second, the homogeneous term of degree $m$ on the real unit sphere has bound $C^{m+1}(m\log(e_0+m))^{m/\alpha}$ by (A1) at order $m$ restricted to rays and a limit at zero. Real polarization and complexification increase the bound by at most $2^m m^m/m!$. For $m\ge2$ factor out $|Y|^2$, bound the remaining powers of $|Y|(m\log(e_0+m))^{1/\alpha}$ by powers of $4\epsilon$, and sum. The polynomial losses after factoring the two powers are harmless.

Write $a$ for normal distance in these coordinates, with own fluid $a>h(Y)$. Extend $u$ smoothly through its wall on a fixed small chart. Only three bounded derivatives of this extension are needed for the cap comparison. For example in the flattened variable $a-h(Y)$ use on the negative side the Taylor polynomial through order three of $u$ in this variable. Denote this $C^3$ extension by $\tilde u$. On $D_j=B_{r_j}\cap\{a>h_j(Y)\}$, $(\Delta+K^2)\tilde u$ has supremum at most $C e^{-c n_j}$, since it vanishes in the true fluid and the discrepancy strip has that width. The same bound holds for $b_j(Y)=\tilde u(h_j(Y),Y)$.

Solve the homogeneous Helmholtz Dirichlet problem on $D_j$ with boundary value $\tilde u-b_j(Y)$ and denote its solution by $v_j$. This datum is the trace of an $H^1$ function and vanishes on the cap graph. The form with principal term $-\Delta$ is coercive on $H^1_0(D_j)$ by zero extension and the Poincaré inequality on the ball for large $j$. Comparing both signs against a sufficiently large constant times $e^{-c n_j}(2-|X|^2/r_j^2)$ gives
$$
             |v_j-\tilde u|\le C e^{-c n_j}\quad\text{on }D_j .    \tag{A4}
$$
The barrier has positive $(-\Delta-K^2)$ image at least $c' r_j^{-2}$ before multiplication, and comparison uses the same coercivity on positive parts. This argument does not differentiate small positional errors of the wall.

Here are the analytic estimates for these particular Dirichlet caps. On scaling by $r_j$ and flattening by $a/r_j=t+g(Y')$, $g(Y')=h_j(r_jY')/r_j$, the field in a fixed small half-ball $t>0$ satisfies
$$
 Lv=(1+|\nabla g|^2)v_{tt}-2\nabla g\cdot\nabla_{Y'} v_t+
        \Delta_{Y'}v-(\Delta_{Y'}g)v_t+(Kr_j)^2v=0,\qquad v|_{t=0}=0 .
$$
The principal coefficients are uniformly small perturbations of the identity and all coefficient derivatives of order $m$ are bounded by $C_2^{m+1}m!$ by (A3) and Cauchy's formula. Squares in holomorphic expressions denote sums of squares without conjugation. The real form is also in divergence form. Interior-to-the-flat-face smoothness follows by tangential difference quotients and the equation, with a uniform first-order energy estimate from the bounded field. To specify, test against a cutoff square times the field on a larger half-ball for the first estimate. Testing the tangentially differenced equation against a cutoff square times the difference bounds its gradient in $L^2$ by the upper coefficient and derivative bounds and the previous local energy. Each tangential difference has zero trace on the flat face. Iteration and recovery of normal derivatives from $Lv=0$ give all fixed orders locally.

Let $\|\cdot\|_r$ be the $L^2$ norm on the concentric half-ball. For $r$ bounded below and $r+\lambda$ in a sufficiently small fixed half-ball and smooth $w$ vanishing on the flat face, 
$$
 \|D^2w\|_r\le C\big(\|Lw\|_{r+\lambda}+\lambda^{-1}\|Dw\|_{r+\lambda}
                   +\lambda^{-2}\|w\|_{r+\lambda}\big).
$$
Indeed cut off radially, extend oddly and apply $\|D^2\cdot\|_2=\|\Delta\cdot\|_2$ by Plancherel. The odd extension belongs to $H^2$ since the traces of the first derivatives match. Absorb the principal perturbation before expanding the cutoff.

Fix a small $R_0$. For $R_0/2\le r<R_0$, order $m$, and $p$ normal differentiations, the estimates just given yield
$$
 \|\partial_t^p\partial_{Y'}^\beta v\|_r
     \le A B^m H^p m! (R_0-r)^{-m},\quad p+|\beta|=m.          \tag{A5}
$$
First choose $H$ large, then $B$ large and $A$ for the initial two orders. Induct on $m$ then $p$. For $p\le1$ use the second derivative estimate on a tangential derivative of order $m-2$ with $\lambda=(R_0-r)/m$. The gap shrink in smaller orders costs at most $(1-1/m)^{-(m-1)}\le e_0$. Dividing by the right side of (A5), the cutoff terms cost at most $C H^2(B^{-1}+B^{-2})$. The commutator terms cost at most $C H^2\sum_{l=1}^{m-2}(C_2/B)^l$, since $\binom{m-2}l l!(m-l)!\le m!$ and the derivative of the solution has at most two normal differentiations. For $p\ge2$, isolate the term with $p$ normal differentiations in the corresponding derivative of $Lv=0$ of order $m-2$ having $p-2$ normal differentiations. Its coefficient is at least one. Other top derivatives have fewer normal differentiations and so cost at most $C/H$. Coefficients are independent of $t$, so the smaller orders contribute at most $C/B+C\sum_{l\ge1}(C_2/B)^l$. This closes (A5).

Sobolev embedding on a smaller fixed half-ball gives pointwise bounds $C^{m+1}m!$ for derivatives, absorbing the fixed factorial shifts and $H^p$. Taylor expansion at zero converges to the solution on a smaller real half-ball by the remainder bound and extends holomorphically to a complex ball. Returning to ambient coordinates by the analytic change and rescaling gives $v_j$ on $|X|\le a_0 r_j$ in $\mathbb C^3$ with uniform bounds for a fixed $a_0>0$.

## 3. Coherence and the common-fluid estimate

On a complex ball of radius $a_1r_j$ with a sufficiently small constant $a_1$ one has
$$
                  |v_{j+1}-v_j|\le C e^{-c_1 n_j}.              \tag{A6}
$$
To see this, rescale by $r_j$. The difference on a fixed complex ball is uniformly bounded and on a small fixed real box $\lambda([1,2]\times[-1,1]^2)$ it is exponentially small by (A4), with the first coordinate the fluid normal. A polynomial of degree $m$ has supremum on the complex ball of radius $\lambda$ at most $C_*^{m+1}$ times its real-box supremum, with $C_*$ independent of $\lambda$. For example expand in the three rescaled Chebyshev bases. Each coefficient is bounded by eight times the supremum by cosine integration, each term on the complex ball is exponentially bounded in $m$ by the recurrence, and the number of terms is polynomial. The Taylor polynomial of the difference through degree $m$ misses the difference on both sets by at most $C(C'\lambda)^{m+1}$ by Cauchy's estimate. First arrange $C_* C'\lambda<1/2$, then choose $m$ the integer part of a small fixed multiple of $n_j$ so multiplication of the real error by $C_*^{m+1}$ still leaves exponential decay. This proves (A6).

Telescoping (A6) with Cauchy estimates gives convergence of every fixed derivative at zero and uniform bounds through any fixed order in the smaller complex balls. These limits are precisely the true one-sided jets. Indeed evaluate the Taylor expansions of $v_j$ and $u$ through each fixed order at $X=r_j V_0$ with $V_0$ in a small real box strictly on the fluid side. The fixed derivative tails in the telescoping sum are $O_m(e^{-c' n_j})$, and (A4) holds on the box. Comparing successive powers of $r_j$ identifies the homogeneous terms as polynomials on the open box.

Apply this to both scalar caps and subtract in common coordinates, taking common scale constants for the two caps. Denote the difference by $d_j$. By hypothesis all its coefficients tend to zero. On $|X|\le a_1 r_j/4$ the degree-$l$ term has modulus at most
$$
                C\sum_{m\ge j}e^{-c_1 n_m}(r_j/(2r_m))^l
$$
by telescoping from infinity with the one-variable Cauchy bound on each complex line. For $l\le\epsilon_1 n_j$ this is $O(e^{-c_1n_j/2})$ with $\epsilon_1$ small, since $\log(r_j/r_m)\le C(m-j)$ while $n_m=2^{m-j}n_j$. The tail of higher degrees in $d_j$ is exponentially small by the uniform analytic bound on its own scale. Thus $|d_j|\le C e^{-c_2 n_j}$ on a fixed shrink. At real own-fluid points in that shrink where a cap comparison falls just outside $D_j$, the strip width is $O(e^{-c n_j})$ by (A3). Both the cap and the physical field vanish on their respective graphs and have bounded first derivatives there, by (A6) on the cap side. This gives the same exponential bound for the difference at such points.

For each small $r$ choose the largest $j$ for which $r$ fits inside the final shrink of $r_j$. Then $r\asymp r_j$, $n_j\asymp r^{-\alpha}/\log(1/r)$. We have proved
$$
    \sup_{E\cap B_r}|V|\le C\exp[-c r^{-\alpha}/\log(1/r)].      \tag{A7}
$$
Only the real scalar solutions underwent the cap and subtraction steps. Their real difference need not be outgoing.

## 4. The one-line argument at the endpoint

Write $x_0=\Re z,\ y_0=\Im z$ for a scalar complex parameter $z$. Take
$$
 z=(D+w^{1/\alpha})^{-1},\qquad \Re w>0,                       \tag{A8}
$$
on the principal branch. Then $|z|<D^{-1}$. The disk of possible real singularities of the complex Helmholtz kernel on the segment from $x_0 e$ to $z e$ is
$$
 \mathcal B_z=\{x_0 e+v:v\cdot e=0,\ |v|\le |y_0|\}.
$$
This follows from simultaneous vanishing of the real and imaginary parts of the complex squared distance. Each of the two tangent planes has inward normal $n$ satisfying $n\cdot e=\sin\delta$. On all of $\mathcal B_z$ both plane heights are at least
$$
 x_0\sin\delta-|y_0|\cos\delta
   =|z|^2(\sin\delta\Re(1/z)-\cos\delta|\Im(1/z)|)
   \ \ge\ D |z|^2\sin\delta,                                   \tag{A9}
$$
since $|\arg(w^{1/\alpha})|<\delta$. The two true walls differ from their tangent planes by $O(|z|^2)$ on $B_{2|z|}$. Hence for $D$ large the entire closed tube of radius $4|z|^2$ about the disk belongs to the local common fluid. This proves clearance at the critical angle, not just in strictly smaller subsectors.

Use the Green formula for $V$ in the tube of radius $2|z|^2$ about $\mathcal B_z$, with the free kernel $\exp(iK\sqrt Q)/(4\pi\sqrt Q)$, $Q=(X-Y)\cdot(X-Y)$ without conjugation. The tube is convex and piecewise smooth, and its area is bounded independently of $z$. At a boundary point $Y=x_0 e+d e+v$, $v\perp e$, and $X=(x_0+i\sigma y_0)e$ with $0\le\sigma\le1$,
$$
 |Q|=\sqrt{d^2+(|v|-\sigma|y_0|)^2}
      \sqrt{d^2+(|v|+\sigma|y_0|)^2}\ge 4|z|^4.
$$
In fact the squared distance misses the nonpositive real axis since such a value would place $Y$ on the closed disk. Use the principal square root. The same tube and branch remain valid for a neighborhood of the segment. Real Green representation near the starting point and analytic continuation along the segment identify the germ at the endpoint. Nearby choices agree because either tube also works along sufficiently nearby segments and the real starting germs agree. Thus every ambient derivative of the resulting germ at $z e$ is a well-defined holomorphic function of $w$. No analyticity of either true wall was used here.

For each fixed multi-index $\beta$, differentiating the kernel and its source normal derivative loses only a fixed power of $|z|^{-1}$. The field on the tube boundary has bound (A7) with $r=2|z|$ and the first derivatives lose at most a further factor $C|z|^{-2}$ by the interior estimate on balls. The latter follows, for instance, by lifting $V$ to the harmonic function $e^{Kq}V$ with one extra real coordinate $q$. Therefore for the holomorphic continuation $F_\beta(w)=(\partial^\beta V)(z e)$,
$$
 |F_\beta(w)|\le C_\beta |z|^{-m_\beta}
      \exp[-c' |z|^{-\alpha}/\log(1/|z|)] .
$$
This is bounded on $\Re w>0$, and for large $|w|$ it is at most $C_\beta \exp[-c''|w|/\log|w|]$. The constants need not be uniform in $\beta$.

Such a bounded holomorphic function is zero. Indeed, otherwise take a real $w_0>1$ where it is nonzero. Map the unit disk to $\Re w>1$ by $w=1+(w_0-1)(1+\zeta)/(1-\zeta)$. For the composed function $f$ let $C_0>\sup|f|$. Circular averages of $\log(C_0/|f|)$ at radii below one are at most $\log(C_0/|f(0)|)$, by the mean inequality for $\log|f|$ (or factor out the finitely many interior zeros at radii avoiding zeros). By Fatou applied to this nonnegative integrand the same finite bound holds in the limit on the unit circle away from $\zeta=1$. But at $\zeta=e^{i\theta}$ near one the integrand is bounded below by $c/(|\theta|\log(1/|\theta|))$, a contradiction.

All derivatives of $V$ thus vanish at the same interior real point of the bisector, so analytic continuation gives $V\equiv0$ in $E$. The complex difference of the totals is outgoing because the prescribed incident terms cancel. Its fixed real projection is zero. Evaluating its FF4 expansion along $Kr=2\pi n$ and $Kr=2\pi n+\pi/2$ and multiplying by $r$ gives both quadratures of the FF4 difference zero. Conversely equal far fields imply equality on $E$ by the outgoing spherical expansion outside a large ball and continuation. Every derivative then agrees at the crossing by the smooth one-sided limits. This proves the claim.

## 5. Threshold check

The logarithm actually enters the divergent circular integral. A stronger loss cannot be justified by the local scalar equation and smallness alone. In a straight sector with complex transverse coordinate $Z=t+ix$ and edge variable $s$, take $w=Z^{-\alpha}$, $|\arg Z|\le\delta$, and
$$
          u=\cos(Ks)\Im\exp[-w(\log w)^{-\epsilon}],
          \qquad 0<\epsilon<1 .
$$
For small $|Z|$ this is a nonzero real Helmholtz solution odd in $x$. Indeed the transverse part is harmonic. For $w=T e^{i\theta}$ in the closed half-plane and $T$ large, the argument in the exponent before the minus sign is $\theta-\epsilon\arctan(\theta/\log T)$. Its cosine is at least $c_\epsilon/\log T$, the worst case being $|\theta|=\pi/2$. The modulus is bounded by $\exp[-c_\epsilon |Z|^{-\alpha}/(\log(1/|Z|))^{1+\epsilon}]$, and differentiation loses only polynomial factors. Thus the scalar solution is flat at the edge. It illustrates a limitation of the local sector proof. It is not a physical reflected scattering field and gives no counterexample with a weaker wall hypothesis.


Use AGENTS.md to verify the above proof for the statement.