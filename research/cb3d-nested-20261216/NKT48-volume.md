# NKT48-2. Exact first volume limit and all leading positive costs after killing the pure column

Use NKT48-1. The following statements apply to **every** smooth strict-shell Dirichlet mode $u\ne0$, with no continuation assumption. Fix any unit $d$. Let $\mathcal W_\epsilon$ be the $H^1(\mathbb R^3)$ closed linear span of translations $\tau_h u(x)=u(x-h)$ with $|h|\le\epsilon$. Measures on this ball give elements of the span by strong continuity. For $w=\eta*u$ put
\[
        c(w)=\hat\eta(kd),\qquad a_\epsilon(w)=\epsilon^{-1/2}\int h\,d\eta(h).
\]
These are well-defined continuous linear functionals on the whole closed span by (2) of NKT48-1 and its converging Taylor series. The first functional is the actual laboratory plane coefficient when the data are pure. Define
\[
 \mathcal W_\epsilon^0=\ker c,\qquad
 L_a u=a\cdot(ikd-\nabla)u,\qquad
 T(a)=\tfrac12 \sum_{D=A,B}\int_{\Gamma_D}|a\cdot n_D|^2|q_D|^2\,dS . \tag{1}
\]
The gradient in $L_a$ is the weak gradient of the zero extension. On the kernel, equipped with its gradient norm, the following assertions hold as $\epsilon\downarrow0$.

1. The unit gradient ball is sent by $w\mapsto w/\sqrt\epsilon$ into an $o(1)$ neighborhood in whole-space $L^2$ of the ellipsoid $\{L_a u:T(a)\le1\}$. In fact $w/\sqrt\epsilon-L_{a_\epsilon(w)}u\to0$ uniformly there, and every limit of the bounded vectors $a_\epsilon(w)$ belongs to that ellipsoid's parameter ball.
2. Each $a$ has recovery vectors with $a_\epsilon(w)=a$, $w/\sqrt\epsilon\to L_a u$ and $\|\nabla w\|^2\to T(a)$. They can be taken linear in $a$. Thus on the entire kernel
\[
 \lim_{\epsilon\downarrow0}\frac1\epsilon\sup_{0\ne w\in\mathcal W_\epsilon^0}
       \frac{\|w\|^2}{\|\nabla w\|^2}
     =\max_{a\ne0}\frac{\|L_a u\|^2}{T(a)}.                          \tag{2}
\]
All norms use the ordinary physical measure, hence full radial weight after axial reduction. The cost matrix is strictly positive by the nonzero-pressure open cone in NKT48-1. The $L_a u$ have full complex rank three: if $L_a u=0$, the compact Fourier transform would vanish on an open set unless the linear multiplier were identically zero.

## 1. Moment limit in the full volume

Uniform Poincaré on a fixed ball containing all supports bounds the $H^1$ norm by the gradient norm. For finite sums or measures use NKT48-1 (2):
\[
   \hat\eta(\xi)=\hat\eta(0)-i\sqrt\epsilon\, a_\epsilon(w)\cdot\xi
           + O(\epsilon^{3/2}|\xi|^2 e^{C\epsilon|\xi|})
                           \quad(\|\nabla w\|\le1).                  \tag{3}
\]
On $c=0$ this gives $\hat\eta(0)=i\sqrt\epsilon\,k a_\epsilon(w)\cdot d+O(\epsilon^{3/2})$. On $|\xi|\le1/\epsilon$ the Fourier error in $w/\sqrt\epsilon-L_{a_\epsilon(w)}u$ is at most
$C\epsilon(1+|\xi|^2)|\hat u(\xi)|$. It tends to zero in $L^2$ by dominated convergence, using the bound by $C(1+|\xi|)|\hat u|$. On $|\xi|>1/\epsilon$ the $w/\sqrt\epsilon$ term costs at most $C\sqrt\epsilon$ in norm by the gradient bound, and the other term has a uniformly vanishing tail. All estimates extend by closure (correct an approximant's $c$ by a multiple of $u$). This proves the uniform convergence claimed in 1.

## 2. Both bank traces

For any sequence with $a_\epsilon(w)\to a$ and bounded gradient norm, put $v=w/\sqrt\epsilon$. On the open shell trimmed by distance $\epsilon$ from both banks, $v$ solves Helmholtz by translation and distributional closure. Beyond distance $\epsilon$ on the opposite sides it vanishes. On the two parallel faces **inside** the shell at distance $\epsilon$, the traces pulled back by the normal map are bounded in $L^2$ and
\[
       \|\nabla w\|^2
           \ge \frac{1-O(\epsilon)}{2}
                   \sum_D\|v|_{\Gamma_{D,\epsilon}}\|_{L^2(dS_D)}^2. \tag{4}
\]
Indeed integrate along each segment from the zero face to the inside face of the $2\epsilon$ collar, apply Cauchy–Schwarz, and use the tubular Jacobian $1+O(\epsilon)$. The collars are disjoint for small $\epsilon$.

These pulled traces converge weakly to $-a\cdot n_D\,q_D$. To verify it, prescribe any smooth test conormal on the inner parallel faces of the trimmed shell. In the fixed tubular charts use the signed distance from the moving boundary times a smooth normal cutoff and the prescribed transported data, with the sign for the outward derivative of the trimmed shell. These tests have zero Dirichlet trace and converge in the interior with all needed derivatives, uniformly bounded. Green integration in the trimmed shell pairs the conormal against the trace of $v$ by a volume integral with $(-\Delta-k^2)$ applied to the test. Its limit follows by the strong $L^2$ convergence of §1, and a second Green formula identifies the trace of $L_a u$. Density and (4) give weak convergence. This proves $\liminf\|\nabla w\|^2\ge T(a)$.

## 3. Recovery by the real three-dimensional spherical wave

Let $\sigma_\epsilon$ be probability area on $|h|=\epsilon$, $j_0(t)=\sin(t)/t$. Take
\[
    w_\epsilon=\sqrt\epsilon\,[-a\cdot\nabla(\sigma_\epsilon*u)
                       +ik(a\cdot d)j_0(k\epsilon)\,u].             \tag{5}
\]
Its translation distribution has the multiplier
$\sqrt\epsilon[-i(a\cdot\xi)j_0(\epsilon|\xi|)+ik(a\cdot d)j_0(k\epsilon)]$.
It lies in the closed span: first take the derivative kernel at a slightly smaller positive radius and mollify inside the ball, using boundedness of $|\xi|j_0(r|\xi|)$ for any fixed positive $r$ and dominated convergence in $H^1$. Then pass to radius $\epsilon$ with the same bound. Continuity gives $c=0$ and $a_\epsilon=a$. 

To compute the energy, the second distributional derivatives of the compact extension are its ordinary piecewise derivatives plus
\[
         q_A n_{A,i}n_{A,j}\,dS_A-q_B n_{B,i}n_{B,j}\,dS_B .
\]
The regular part and the carrier term cost $O(\sqrt\epsilon)$ in the gradient norm of (5). For any fixed smooth sheet density $b$, uniformly on that sheet's collar except for the null terminal faces,
\[
     \sigma_\epsilon*(b\,dS)(x+r n(x))
                =\frac{b(x)+O(\epsilon)}{2\epsilon},\qquad |r|<\epsilon .
\]
For detail use tangent polar coordinates $x+l e+O(l^2)n(x)$ on the sheet, with area $(1+O(l^2))l\,dl\,d\varphi$. The squared distance from $x+r n(x)$ is $r^2+l^2(1+O(\epsilon))$ and its $l$ derivative is $2l(1+O(\epsilon))$ in the relevant range. The unique positive root at squared distance $\epsilon^2$ then gives the formula using the density $\delta(|h|^2-\epsilon^2)/(2\pi\epsilon)$ for $\sigma_\epsilon$. This also follows by testing the convolution first against smooth volume functions. The sheet contribution vanishes outside the collar. Integrating its squared norm with the prefactor $\epsilon$ yields exactly $T(a)+o(1)$. The construction is linear in $a$. This proves 2 and (2).

In the pure matched case each limiting $L_a u$ is the restriction of an outgoing field in the full inner exterior since $L_a p=0$. For a smooth mixed match the part $L_a Hh$ need not vanish. The cost and the strong convergence themselves hold in either case. In particular positivity of all the first three independent translation directions after the carrier projection does not exploit purity.
