# A relative lower bound on the discrepancy of the two sides of one true wall

This author argument uses the notation and estimates of **signed.md** and **balance.md** in mt-20261221. It assumes a true local second zero sheet in addition to the formal jet. It puts no sign requirement on the wall discrepancy.

## 1. Statement

Use orthonormal $(a,u,s)$ centered at $P$. Let $M$ interchange $a,u$, and let $R$ fix $a,s$ and reverse $u$. The actual fluid locally is $a>H(u,s)$, with $H$ smooth and flat at $P$. Take $V=\Re(\eta U_A)$ for a true exterior total with the prescribed unit plane and outgoing scattered part, $|\eta|=1$ fixed. Assume
$$
       \partial_u\partial_a V(P)\ne0,\qquad
       V(a,H(a,s),s)=0\quad\text{for } a>\gamma(s)
                         \text{ sufficiently near } P,           \tag{T1}
$$
where $\gamma(s)=H(\gamma(s),s)$ is the smooth fixed point near zero. Such a point exists and is unique locally since $H_u(P)=0$. The second condition is an actual zero on the reflected wall on its exposed side, with no assertion about hidden components. Indeed the point is in the first fluid because $a>H(H(a,s),s)$ there by strict monotonicity of $a-H(H(a,s),s)$ and its zero at $\gamma$. In a true mirror match, if the local common quadrant is exposed and $P$ lies on the mirror, the second condition follows by approaching this wall from that quadrant. The condition also implies the formal restriction $V(a,0,s)=0$ at $P$, since the reflected graph is flat and all derivatives of the zero trace vanish at the limiting point. This is (B1) of **balance.md**.

Put $r=\sqrt{u^2+s^2}$. Then for every $C>0$ there are points arbitrarily close to $P$ with $u>0$ and
$$
          |H(u,s)-H(-u,s)|> C\sqrt r\, |H(u,s)|.                  \tag{T2}
$$
The identical statement holds with $|H(-u,s)|$ or the sum of the two absolute values on the right, by the triangle inequality and absorption for small $r$. Thus even if the discrepancy changes sign arbitrarily often, it cannot everywhere be a relative $O(\sqrt r)$ error. In particular a relative error bounded by a fixed positive power of $|H(u,s)|$ is impossible. Neither a nonzero absolute asymmetry nor an order assumption is part of the hypotheses.

We recall the inputs from **balance.md**. Write
$$
 \begin{gathered}
    W=V+V\circ R,\quad w=-W/2,\quad
    H_e=\tfrac12(H(u,s)+H(-u,s)),\quad D=H-H_e,\\
    V(a,u,s)=(a-H(u,s))Q(a,u,s),\qquad
    q(u,s)=V_a(H(u,s),u,s),\quad
    q_o=\tfrac12(q(u,s)-q(-u,s)),\qquad L=Dq_o .
 \end{gathered}
$$
The smooth graph $h=H_e+E$ of (B6) lies above both graphs, is flat and even in $u$, and $w$ solves Helmholtz above it. Its trace $g$ on this graph differs from $L$ by the error (B7). For
$$
       B_j=\int_{0<r<r_*} r^{-j}|L|\,\frac{dr}{r}\,d\theta
$$
we use $\sum_{j\ge1} B_j^{-1/j}<\infty$ from (B3). That statement concerns the true single-plane setting of **balance.md**. It is the input allowing us to keep the borderline exponent in (T2).

## 2. The rotated point in the actual fluid

Suppose, to the contrary, that $|D|\le C\sqrt r |H(u,s)|$ throughout the half-neighborhood $u>0$. Write $Y=(u,s)$, $X=(h(Y),Y)$ and $a_0=H(0,s)$. Denote by $\tilde I_L(Y)$ and $\tilde I_W(X)$ the local unweighted integrals in (B7) with the radii enlarged from $r^4$ to $3r^4$. They are flat in $r$. For $u>0$ we claim
$$
 |L(Y)|\le C\sqrt r\, |W(u,0,s)|\,{\bf1}_{\mathcal G}
                     +C_M r^M(\tilde I_L(Y)+\tilde I_W(X))        \tag{T3}
$$
for any fixed $M>0$, where $\mathcal G$ consists of
$$
                   u>C_0(|a_0|+E(0,s))
$$
with a large fixed $C_0$. The first term is evaluated only there. In particular $u>h(0,s)$ there, so this is a legitimate comparison point.

To prove this, reverse the sign of $V$ if necessary so that $Q_u\ge c>0$ after shrinking the neighborhood. Approximation of the graph by its tangent plane gives $|a_0-\gamma|\le o(1)|\gamma|$ by the small bound on $H_u$. At $(a,u,s)=(\gamma,\gamma,s)$ the value of $Q$ is zero, by (T1) and continuity. For $Y\in\mathcal G$ one has $u>\gamma$ and hence $Q(u,H(u,s),s)=0$ by (T1). The exact identity
$$
                  W(u,0,s)=2(u-a_0)Q(u,0,s)
$$
and the mean value theorem yield $|W(u,0,s)|\ge c u |H(u,s)|$. Smooth oddness gives $|q_o|\le C u$, which proves (T3) there.

On the complementary strip, $u$ is smaller than every fixed power of $|s|$ up to fixed constants. We have
$$
       |a_0|\le C |Q(a_0,0,s)|=C |W_a(a_0,0,s)|/2 .
$$
Indeed compare to $Q(\gamma,\gamma,s)=0$ using $Q_u\ge c$ and $|a_0-\gamma|\le o(1)|\gamma|$. Moving the derivative up to $(h(0,s),0,s)$ costs $O(E(0,s))$. The cone interpolation for $W_a$ and the estimate (B8) for $E$ in §2 of **balance.md** now give
$$
       |a_0|+E(0,s)
             \le C\big(\tilde I_W(X)^{2/3}+\tilde I_L(Y)^{2/3}\big).
$$
The enlarged radii suffice because the two centers have shifted by $O(u)=O(r^N)$ for every fixed $N$. On this strip $|D|+|q_o|\le C u$ by smooth oddness. Their product satisfies the error term of (T3) by flatness of the integrals. This proves the claim. It avoids dividing by a wall factor inside the narrow strip where its smallness would not be controlled.

## 3. A cylinder estimate in $L^2$

We change the cutoff radius and use a sharper trace norm than in **signed.md**. Keep $b=a-h(u,s)$ as the flattened variable, $(b,u,s)=e^{-t}\theta$ with $\theta\in S^2_+$, and write $\mathcal C=\mathbb R\times S^2_+$, $\Sigma=\{\theta_u=0,\ \theta_b>0\}$ including the free $t$ coordinate. All cylinder measures are the product measures. Let $n$ be a large positive integer, $\tau=n-1/2$,
$$
                 T=\log n+T_0,\qquad T_0\ge0 .
$$
As in (S2) extend the coefficients of the flattened equation using a cutoff equal to one for $t\ge T$ and zero for $t\le T-1$ on the perturbation and potential. Let $P_\tau=e^{\tau t}P e^{-\tau t}$, and consider
$$
         P_\tau Z=f,\qquad Z|_{\partial\mathcal C}=G.
$$
For the application $Z$ is smooth, vanishing toward the lower end and rapidly decaying with each derivative toward the upper end by flatness. We prove, with constants independent of $T_0\ge0$,
$$
 \begin{split}
        \|Z\|_2&\le C(\|G\|_2+n^{-1}\|f\|_2),\\
        \|Z|_\Sigma\|_2&\le C n^{1/2}(\|G\|_2+\|f\|_2).
 \end{split}                                                      \tag{T4}
$$

For the first inequality use the adjoint zero Dirichlet solution $P_\tau^* z=F$, with smooth compactly supported interior $F$. The unperturbed multiplier on the time Fourier transform and the odd spherical harmonics of degree $l$ has modulus
$$
      |i\xi+\tau-l|\,|i\xi+\tau+l+1|
                         \ge c n(1+|\xi|).
$$
Here $\tau$ is half integral. Together with the $H^2$ multiplier estimate of (S3) this gives
$$
        n\|z\|_2+n\|z_t\|_2+\|\nabla z\|_2+n^{-1}\|z\|_{H^2}
                                                      \le C\|F\|_2.
$$
The first derivative bound also follows by interpolation. The same estimates hold for the full operator by the Neumann series as in (S3): the perturbation after the unperturbed inverse has $L^2$ norm $O(e^{-2T}/n+n^3 e^{-60T})$. Consequently, with $\Delta_{\mathcal C}=\partial_t^2+\Delta_{S^2}$,
$$
       \|(\Delta_{\mathcal C}+\tau^2+\tau)z\|_2\le C\|F\|_2,
$$
since the time drift $(2\tau+1)z_t$ is controlled by the improved $z_t$ estimate.

For the boundary bound take a smooth bounded vector field $N$ with bounded derivatives, equal to the unit outward normal on the equator. Twice the real part of the pairing of $(\Delta_{\mathcal C}+\tau^2+\tau)z$ with $N z$ (directional derivative) is the boundary integral of $|\partial_\nu z|^2$ up to a term bounded by $C(\|\nabla z\|_2^2+n^2\|z\|_2^2)$. Indeed integrate the Laplacian by parts once, then integrate the derivatives $N(|\nabla z|^2)$ and $N(|z|^2)$ by the divergence theorem. The tangential derivatives vanish on the boundary and $z$ has zero trace. The identity passes to $H^2$ Dirichlet functions by approximation and cutoff in $t$. This gives $\|\partial_\nu z\|_2\le C\|F\|_2$ and the same bound for the actual conormal, since the boundary gradient is normal and the matrix bounded. Green's identity now gives the first estimate in (T4) by duality, as all first-order boundary terms contain the trace of $z$.

For the second estimate let $x=\theta_b$ denote the angular height, $0<x\le1$. First test the equation with $\bar Z$ times the square of a cutoff which is zero for $x\le1/n$ and one for $x\ge2/n$. Integration by parts and uniform ellipticity give
$$
       \|\nabla Z\|_{L^2(x\ge2/n)}^2
                             \le C(n^2\|Z\|_2^2+\|f\|_2^2).      \tag{T5}
$$
The cutoff derivatives and first-order coefficients cost $O(n)$ and the zeroth-order coefficient $O(n^2)$; each mixed gradient term is absorbed by the gradient square. Apply the ordinary multiplicative trace inequality to $Z$ times a cutoff vanishing at $x\le2/n$ and one at $x\ge3/n$. It can be extended by zero to the full cylinder and tested on the great circle in $\Sigma$. The squared trace norm is bounded by $C\|Z\|_2(n\|Z\|_2+\|f\|_2)$, using (T5). For example this inequality follows by integrating the normal derivative of the squared modulus in a fixed collar of that great circle, with a cutoff away from it.

Next multiply the equation by $\chi_1\bar Z$ with $\chi_1=x\chi_0(nx)$, where $\chi_0$ is a smooth nonnegative cutoff, equal to one through argument $5$ and zero above $6$. The principal divergence matrix is symmetric and real, up to moving lower-order terms into the first-order part. For its cutoff term use $\Re(\bar Z\nabla Z)=\nabla |Z|^2/2$ and integrate by parts once more; the boundary cost is $C\|G\|_2^2$ and the volume cost $C n\|Z\|_2^2$ since the first derivatives of $\chi_1$ are bounded and the second cost $O(n)$. The first-order terms are absorbed using the weighted gradient and $n^2\chi_1\le C n$. Thus
$$
 \int_{x<5/n} x|\nabla Z|^2
               \le C(\|G\|_2^2+n\|Z\|_2^2+\|f\|_2^2).           \tag{T6}
$$

A local weighted trace inequality at the two endpoints of the angular semicircle removes any singularity in (T6). In each pole chart use $(x,y)=(\theta_b,\theta_u)$; the smooth measures and metrics are uniformly comparable to their Euclidean versions. For a function $B$ supported in this chart, use polar coordinates $x=\rho\sin\phi$, $y=\rho\cos\phi$, $0<\phi<\pi$. One has
$$
 \int_0^\infty |B(x,0)|^2\,dx
      \le C\int_{x>0}\left(\frac{|B|^2}{\rho}
                        +x|\nabla B|^2\right) dx\,dy
      \le C'\int_{x>0}x|\nabla B|^2\,dx\,dy .                     \tag{T7}
$$
For the first inequality use the one-dimensional $H^1$ bound at $\phi=\pi/2$ on $[\pi/4,3\pi/4]$ for each $\rho$ and integrate in $d\rho$. For the second, the vector field with polar components $(2\sin^2\phi,\sin(2\phi)/2)$ has divergence $1/\rho$, vanishes at $x=0$ and has squared length times $\rho$ bounded by $C x$. Integration by parts against $|B|^2$ followed by Cauchy–Schwarz proves the estimate. A small deleted half-disk at the origin gives no limiting boundary term for smooth $B$.

Apply (T7) for each $t$ to $B$ equal to $Z$ times a fixed chart cutoff and a cutoff in $nx$ which is one through $3$ and zero above $4$. The squared derivative of this latter cutoff times $x$ costs $O(n)$. Integrate in $t$ and use (T6). Combined with the previous trace estimate for $x\ge3/n$ and the first estimate of (T4), this proves the second estimate in (T4).

## 4. Rotation, absorption and the limiting moment

Take $\chi$ zero for $t\le T$ and one for $t\ge T+1$, with a fixed translated smooth transition. Let $v$ denote the flattened $w$. Set
$$
      Z=e^{\tau t}\chi v,\quad G=e^{\tau t}\chi g,\quad
      \Lambda=e^{\tau t}\chi L,\qquad A_n=C(T_0)^n n^n .
$$
We may enlarge the finite base $C(T_0)$ below. The commutator $f=e^{\tau t}[P,\chi]v$ costs at most $A_n$ in $L^2$, using only local values and first derivatives on the cutoff slab. The same bound holds for the boundary terms on $T\le t\le T+3$. We claim
$$
 \begin{split}
  \|G-\Lambda\|_2
       &\le A_n+C_M e^{-MT}(\|\Lambda\|_2+\|Z\|_2),\\
  \|\Lambda\|_2
       &\le A_n+C e^{-T/2}\|Z|_\Sigma\|_2
                          + C_M e^{-MT}(\|\Lambda\|_2+\|Z\|_2).
 \end{split}                                                      \tag{T8}
$$
Here $C,C_M$ are independent of $T_0\ge0$. For the error terms in (B7) and (T3), take $t\ge T+3$. On the enlarged balls of radii $3r^4$ the corresponding log radii $t'$ satisfy $|t'-t|\le C r^3$, hence $\chi(t')=1$ and $n|t'-t|\le C$. The physical volume elements are $e^{-3t'}$ and $e^{-2t'}$ times the cylinder measures in the two cases. By Cauchy–Schwarz on slabs of bounded volume, the errors after multiplication by $e^{\tau t}$ are bounded by $C_M e^{-Mt}(\|Z\|_2+\|\Lambda\|_2)$, which integrates as claimed.

For the first term of (T3), it suffices to integrate in $u>0$ by evenness of $L$. In flattened coordinates the meridian point has $(b',u',s')=(u-h(0,s),0,s)$, with $b'>0$ on $\mathcal G$. The map $(u,s)\mapsto(b',s')$ is injective with Jacobian one. Its radius differs from $r$ by at most $|h(0,s)|=O_N(r^N)$ for all $N$. Thus the log shift costs a uniformly bounded factor in the exponential weight, the new cutoff is one, and the measures $du\,ds/r^2$ and $db'\,ds'/((b')^2+(s')^2)$ are uniformly comparable. The latter is precisely the meridian product measure. The $\sqrt r$ in (T3) gives $e^{-T/2}$, proving (T8). This rotation is evaluated only in the actual comparison domain.

By (T4), the coefficient multiplying $\|G\|_2$ in the principal term of (T8) is at most $C n^{1/2}e^{-T/2}=C e^{-T_0/2}$. Choose the fixed $T_0$ sufficiently large to absorb it, and use any fixed $M>1$ for the errors. Then for all large $n$,
$$
                     \|\Lambda\|_2+\|G\|_2+\|Z\|_2\le C A_n .
$$
In particular $B_{n-1}\le C' A_n$: on $t\ge T+1$ integrate $\Lambda$ against $e^{-t/2}$ by Cauchy–Schwarz, and the remaining fixed lower endpoint through $T+1$ costs at most $A_n$ by boundedness. This would give $B_{n-1}^{-1/(n-1)}\ge c/n$ for all large $n$, contradicting the series assertion of (B3). This establishes (T2).

If only the strict exponent $r^{1/2+\delta}$ with $\delta>0$ is in question, the same proof can omit the series criterion: take $T=\lambda\log n$ with $1/(1+2\delta)<\lambda<1$ and sufficiently close to one, retaining the small perturbation estimates. The resulting $C^n n^{\lambda n}$ bounds on the weighted field force cone decay $\exp(-c r^{-1/\lambda})$ by the same optimization as in **signed.md**, §4. The sector proof works with any sector exponent strictly between $1$ and $1/\lambda$, and contact propagation gives the contradiction. The series input is what reaches the displayed borderline in this argument.
