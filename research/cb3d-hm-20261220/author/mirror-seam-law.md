# Exact real derivative on analytic patches joined at one nonanalytic curve

HM author proof. This addresses a class left open by the density theorem of mirror-phase-rigidity.md. The wall here can be analytic on **both** sides of the exceptional curve. The surface at the curve is smooth and nonanalytic. We require no rotational patch, no angular analyticity of actual fields and no global analytic completion. The proof uses the three-dimensional kernel constructed in mirror-seam-kernel.md.

## 1. Local hypotheses

Let $A$ be an original legal obstacle with the actual total $U$ and wall pressure $q_A$ for the prescribed unit plane. On an open wall patch use a real analytic reference surface $\Sigma$ and a closed analytic seam in that surface. Write $(n,s,\phi)$ for its analytic coordinates of mirror-seam-kernel.md, with $\phi$ arclength on the seam. Suppose the own fluid has $n>-d(s,\phi)$ and the true wall has $n=-d(s,\phi)$. Here $d$ denotes displacement in this proof. Assume $d$ is smooth, zero for $s\le0$, strictly positive for $s>0$ small. In particular **the whole model interior $n>0$ is in the own fluid**. On the positive side assume the uniform expansion
$$
 \begin{split}
 \delta(s)&=\exp(-c s^{-p}),\qquad c>0,\quad p>0,\\
 d(s,\phi)&=\delta(s)\big(D_0(\phi)+s^\alpha D_1(\phi)+o(s^\alpha)\big),
       \qquad D_0>0 . 
 \end{split}                                                       \tag{S11}
$$
Here $D_i$ are smooth, $D_1/D_0$ is nonconstant on each open interval, $0<\alpha<\min(1,p)$, and if $p$ is not an integer take $\alpha<\lceil p\rceil-p$. For example $p=1$ and $\alpha=1/3$ suffice. There is no derivative bound on the relative error in (S11). Smoothness of the true graph already makes all fixed derivatives of $d$ flat at zero.

Suppose a nonzero real analytic complex Helmholtz solution $Y$ is defined across the whole patch, including the seam. Write $[a,b]$ for the determinant of the two real pairs of field values, so $[Y,q_A]=\Im(\overline Y q_A)$.

**Theorem.** The condition
$$
                  [Y,q_A]=0\quad\text{on the true wall patch}       \tag{S12}
$$
is impossible if $p\ge1$. For $0<p<1$ it is impossible unless $Y$ vanishes identically on the reference surface near the seam. In the last case an additional test on the analytic continuation of that surface can exclude the exception, as specified below.

In particular take any exposed patch in (10) lying strictly in $G_{MA}$, including the seam, so its reflection is interior to the own fluid of $A$. Take $Y=(\lambda U+V_H)\circ M$ with $H$ the true smooth real velocity on the complete wall. If $p\ge1$, or if the exception is excluded for both types of comparison at infinity, then
$$
                 \lambda\mathcal L(A)+\mathcal L'(A)H=0
                         \quad\Longrightarrow\quad \lambda=0,\ H=0 .
                                                                    \tag{S13}
$$
The same implication holds directly from the perpendicular real component of the reflected-wall test for this $Y$. Indeed outgoing recovery on $E$ and the trace give (S12), as in mirror-phase-rigidity.md §1. The theorem forces $Y$ to be zero in a neighborhood, giving $\lambda=0$ by continuation to the own infinity, then $H=0$ by the derivative trace and density of nonzero true pressure. No boundary motion is prescribed on the hidden face. The assertion with $\lambda=1,H=0$ includes the actual nonlinear plane experiment on this particular body.

## 2. A real angular test with exact cancellation on one side

Represent $U$ by its two real components and put $v=U|_{n=0}$, $Q=\partial_n U|_{n=0}$. The model evaluation is physical for $s>0$ and is the ordinary wall trace for $s\le0$. These functions are smooth up to the seam. Each nonzero real linear combination of the two components of $Q$ has some finite transverse coefficient not identically zero along the curve. Here is the reason. The corresponding real solution of the true Dirichlet problem cannot vanish identically because of its nontrivial sinusoidal term at infinity. It has finite boundary order at the smooth wall by the local frequency proof in rim-moments.md §5. If all transverse coefficients of the component of $Q$ vanished identically, all its mixed jets at the curve would vanish. The same is true of that component of $v$ by the exact negative-side wall. The equation then kills all jets of that component of $U$ by recursion in the normal direction, a contradiction.

Assume (S12). Use $Y_*=Y$ if $Y|_{n=0}$ is not identically zero near the curve. Otherwise $Y_*=Y/n$ is real analytic by division, and its model trace is not identically zero since zero Cauchy data on the reference surface would kill $Y$. In this second case we assume $p\ge1$. The new field $Y_*$ is used only as an analytic amplitude. In both cases write
$$
                 Y_*|_{n=0}=s^l a(s,\phi),\qquad
                            a_0(\phi)=a(0,\phi)\not\equiv0,
$$
taking the first global nonzero transverse coefficient on the curve. The pair $a$ is analytic. On the positive side $Y_*$ still obeys the actual law since $n=-d\ne0$. The physical derivative $U_n(-d,s,\phi)$ is a nonvanishing real geometric factor times $q_A$, because $\partial_n$ crosses the graph and $U$ is zero there. By Taylor expansion on the true fluid segment,
$$
 \begin{split}
        [a,Q]&=O(s^{-l} d),\qquad
        v=dQ+O(d^2),\\
        v_s&=d_s Q+d Q_s+O(d |d_s|+d^2).
 \end{split}                                                       \tag{S14}
$$
The last estimate follows by differentiating the integral Taylor formula from $0$ to $-d$. No extension into the material is required.

For any fixed real trigonometric polynomial $\Phi$ on the arclength circle use the **analytic** amplitude $a_\Phi=\Phi a$ in (S9). The complex continuation in that construction uses an auxiliary imaginary unit on each real component. If $Y_*=Y$, then $v=0$ on $s<0$ and $[a,Q]=0$ there by (S12). Consequently (S9), including its integral from $-R$ to $s$, is zero for negative $s$. The holomorphic one-sided trace argument of §3 of mirror-seam-kernel.md gives $\mathcal C_{a_\Phi}=0$ also for all small positive $s$.

If $Y_*=Y/n$, there is no such negative-side pressure identity. However $v=0$ there and (S14) on the positive side gives
$|\mathcal C_{a_\Phi}(s)|\le C s^{-N}\delta(s)$.
Indeed $[a,v_s]=d[a,Q_s]+O(|d_s|s^{-l}d+d^2)$, $d_s$ is flat, and the integral term is bounded by a constant times $\int_0^s\delta(t)\,dt$. Thus (S10) applies when $p\ge1$, and again $\mathcal C_{a_\Phi}=0$.

Put $Q=s^j(q(\phi)+O(s))$ with $q$ smooth and not identically zero. We do not assume $q$ analytic. Taking imaginary parts of (S9) and dividing by $\delta(s)$ now gives
$$
 \begin{aligned}
 0={}&\int \Phi\,\frac{d}{\delta}\, B(s,\phi)\,d\phi
       +\frac1{\delta(s)}\int_0^s\!\!\int
          \mu(t,\phi)\,[\Im K_{\Phi,n}(0,t,\phi;s), v(t,\phi)]
                           \,d\phi\,dt +O(s^\infty),\\
 &\hspace{30mm} B(s,\phi)=\mu(s,\phi)[a(s,\phi),Q_s(s,\phi)].
 \end{aligned}                                                     \tag{S15}
$$
Here $O(s^\infty)$ means bounded by each fixed power as $s\downarrow0$, and $K_\Phi$ is the exact kernel for $a_\Phi$. This follows from (S14), including the flat gain in the $d_s$ term, and $[a,v]=O(s^{-l}d^2)$. The real part of the kernel away from the diagonal is not assumed to vanish.


## 3. Two angular moments and the real direction of the pressure

By (S14), $[a,Q]$ is flat and $[a_0,q]=0$. Let $\beta_*=j+p+1$. The integral term in (S15) has the expansion
$$
 \frac{s^{\beta_*}}{2cp}
   \left(\int\Phi [a_0,\partial_\phi^2(D_0 q)]\,d\phi
      +s^\alpha\int\Phi [a_0,\partial_\phi^2(D_1 q)]\,d\phi
      +o(s^\alpha)\right).                                        \tag{S16}
$$
To check it, (S6)–(S7) give
$$
 \Im K_{\Phi,n}(0,t,\phi;s)
    =\tfrac12\big(\partial_\phi^2(\Phi a_0)+c_0(0,\phi)\Phi a_0\big)
           +O_\Phi(s)\qquad (0\le t\le s).
$$
The scalar term has zero bracket with $q$. Use $v(t)=d(t)t^j(q+O(t))+O(d(t)^2)$ and $\mu(t)=1+O(t)$, and integrate by parts twice around the closed curve. No angular derivatives of the small relative error in (S11) occur. Finally for $b=j,j+\alpha$,
$$
         \int_0^s \delta(t)t^b dt
             =\frac{\delta(s)s^{b+p+1}}{cp}(1+O(s^p)),
$$
by differentiating the displayed leading term and integrating, since the derivative error has relative size $O(t^p)$. Our choice $\alpha<\min(1,p)$ justifies (S16).

Every Taylor coefficient of the smooth $B$ below degree $\beta_*$ must vanish. Otherwise take the first such coefficient and a polynomial $\Phi$ detecting its integral against $D_0>0$ in (S15). If $p$ is nonintegral, then $B=O(s^{\lceil\beta_*\rceil})$ and this is $o(s^{\beta_*+\alpha})$ by hypothesis. Put $B_*=0$ in this case. If $p$ is integral, write $B=s^{\beta_*}(B_*+O(s))$. Thus (S15) and (S16) at the two successive powers, tested against all real trigonometric polynomials, give
$$
                 D_i B_*+\frac{1}{2cp}
                     [a_0,\partial_\phi^2(D_i q)]=0
                   \qquad (i=0,1).                                \tag{S17}
$$
The integer resonance of the rate is included. One cannot simply ignore the term $B_*$ at such a rate.

Subtract $D_1/D_0$ times the first identity from the second. Since $[a_0,q]=0$, the result is
$$
              2D_0\,\partial_\phi(D_1/D_0)\,[a_0,q_\phi]=0 .
$$
The derivative factor is nonzero on a dense open set by the ratio assumption. Thus $[a_0,q_\phi]=0$ everywhere. There is an interval where both $a_0$ and $q$ are nonzero, since $a_0$ is analytic and nontrivial and $q$ is smooth and nontrivial. On that interval $q$ is a nonzero scalar times $a_0$, so $[a_0,\partial_\phi a_0]=0$. Therefore $a_0$ lies along a fixed real line there. Analytic uniqueness of its component perpendicular to that line propagates the direction around the curve. It follows also that $q$ lies on that line everywhere by density and continuity. This argument uses neither $J$ symmetry nor absence of phase winding.


## 4. The second physical phase

Rotate the two real components by a fixed rotation so that the limiting line is the first coordinate axis. Write
$$
       a_1=b_1(\phi)+O(s),\qquad Q_1=s^j(q_1(\phi)+O(s)).
$$
Here $b_1$ is analytic and not identically zero, $q_1$ smooth and not identically zero. If $a_2$ were identically zero, flatness of $[a,Q]$ would make $Q_2$ flat on every subarc where $b_1\ne0$, hence along the full curve by density. This is impossible by the physical finite order argument. Thus
$$
         a_2=s^m(b_2(\phi)+O(s)),\qquad m\ge1
$$
for analytic nontrivial $b_2$. Flatness of $[a,Q]$ implies
$$
       Q_2=s^{j+m}(q_2(\phi)+O(s)),\qquad b_1 q_2=b_2 q_1.
$$
Indeed compare Taylor coefficients first wherever $b_1\ne0$, then by smoothness everywhere. In particular
$$
       B(s,\phi)=m\, b_2 q_1\,s^{j+m-1}+O(s^{j+m}) .
$$
The coefficient is nonzero somewhere, since an analytic $b_2$ cannot vanish throughout an open subarc.

On the other hand the second term of (S15) is $O(s^{j+m+p})$. In the bracket the second component of the test kernel is $O(s^{m-1})$ by (S8) and the first is bounded. The two components of $v(t)$ have orders $\delta(t)t^j$ and $\delta(t)t^{j+m}$ by (S14). Apply the same elementary integral bound as in §3. Thus a polynomial $\Phi$ with nonzero integral against $D_0 b_2 q_1$ contradicts (S15) at order $j+m-1$. This finishes the proof.

## 5. Checking the exception by true continuation

For $0<p<1$ the negative-side argument works without a logarithmic threshold whenever $Y|_\Sigma$ is not identically zero. We record three ways to certify this for the actual comparison field, each requiring the stated geometric continuation.

1. Suppose the reference surface continues as a connected real analytic surface in the domain of $Y$ to points escaping to infinity. For $Y=\lambda p_{\rm inc}+$ outgoing with $\lambda\ne0$, its modulus is bounded below near infinity. Zero on the reference germ would propagate on that surface, a contradiction.
2. If the continuation gives a closed analytic surface bounding a region in the domain of $Y$ where $k^2$ is below its first Dirichlet eigenvalue, zero on the germ would give zero on the enclosed region and hence throughout. Small ellipsoids strictly in the comparison fluid suffice. This is an optional test of the reference surface, not a spectral assumption in the $p\ge1$ theorem.
3. If the continuation is an entire graph
$$
             x=L+u^\top T u,\qquad u=(y,z),\qquad T>0
$$
in the domain of $Y$ and the full upper horn lies there as well, then a purely outgoing $Y$ cannot vanish on it either. To verify this, let $Y$ be nonzero. Its outgoing expansion outside a large sphere has the form
$$
       Y(r\omega)=\frac{e^{ikr}}{r}\mathcal A(1/r,\omega)
$$
with $\mathcal A$ analytic jointly near $1/r=0$ and the positive axial direction. This follows by the physical free-space Green representation from a fixed enclosing sphere, expanding $|r\omega-X|-r$ analytically at inverse radius zero for bounded sources. A zero analytic germ would kill the far field on an open set and hence everywhere by analyticity, impossible by Rellich.


Put $\epsilon=r^{-1/2}$ and use $\omega=(\sqrt{1-\epsilon^2|v|^2},\epsilon v)$ on the sphere cap inside the horn. The scaled cap converges to the ellipse interior $v^\top T v<1$ and stays bounded. Analyticity gives
$$
 \mathcal A(\epsilon^2,\omega)=\epsilon^m P(v)+O(\epsilon^{m+1})
$$
uniformly there, with $P$ a nonzero polynomial. Indeed take the first nonzero term of the Taylor series with inverse radius weighted two and transverse angle weighted one. Distinct monomials of a given weight have distinct transverse monomials. At fixed angle the operation $\partial_r$ on this amplitude equals $-(1/r)^2\partial_{(1/r)}$ and raises the weighted order by at least two. Therefore
$$
   \int_{\text{cap}}\Im(\overline Y\,\partial_r Y)\,dS
       = k\epsilon^{2m+2}
          \left(\int_{v^\top T v<1}|P(v)|^2\,dv+o(1)\right)>0 .
$$
Here $d\omega=\epsilon^2(1+O(\epsilon^2))\,dv$. But the imaginary flux through this cap must be zero by Green on the part of the source-free horn inside the sphere, because the remaining boundary has zero Dirichlet data. This contradiction proves the outgoing claim.

All continuation tests require actual membership of the continued surface and, where used, its indicated side in the domain of $Y$. They cannot be inferred solely from a formal analytic parametrization. In the mirror case the domain for $Y=W\circ M$ is $G_{MA}$.

For comparison, for a genuine nonlinear match at a strictly exposed nonanalytic point, $Y=U\circ M$ itself would vanish there on the **entire smooth wall germ**, so the known analytic-zero-graph argument already excludes it. The new content at such a seam is incompatibility even of the one real pressure condition, which permits a nonzero comparison trace, and the corresponding unrestricted real derivative. The local obstruction also applies to the two-independent-body conclusion (C1) and the bounded-control exclusion (C2)–(C5) of mirror-phase-cost.md with the same proof, when the relevant comparison exception has been excluded. The weak-limit traces are identified on the whole interior exposed patch, seam included, before (S12) is used.

