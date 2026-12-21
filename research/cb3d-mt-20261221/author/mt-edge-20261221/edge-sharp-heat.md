# A physical exclusion for arbitrary finite sums of heat profiles at one point

The argument uses only **edge-sharp-sparse.md**, §§1–4 up to (A7), including the physical hypotheses, the elementary wall facts, and the proof of sectorial analyticity there. The sparse-rank hypothesis (A3) is dropped. There is no rank hypothesis here. In particular this addresses the local heat profile (J1) of **../mt-cost-20261221/cost11-profile.md** independently of the phase of the complex pressure anywhere on the seam.

## 1. The class excluded

Use the same legal obstacles $A,MA$, prescribed single plane, mirror, visible orthogonal crossing, signs and analytic coordinates
$$
       X(a,u,s)=\gamma(s)+\frac{a+u}{\sqrt2}N(s)
                                 +\frac{u-a}{\sqrt2}e_x
$$
as in (A1). In particular the chosen real analytic planar curve has unbounded image in one parameter direction, and can just be the straight tangent line in the mirror. Use $a=H(u,s)$ for the true $A$ graph near $P$ with fluid on the increasing $a$ side. Assume the one-point estimate (A2) for some $\alpha>1$ at $P$. This includes (10) as well as the bounds obtained by replacing its logarithm by any fixed positive power of that logarithm, by taking $1<\alpha<2$ and enlarging the constant. No control at the other base points is required.

Suppose the **formal** wall jet at $P$ has the representation
$$
 \widehat H(u,s)=u^2\sum_{i=1}^N a_i(u)
      \exp\!\left(h_i(u)\partial_s^2+\tau_i(u)\partial_s\right)b_i(s).
                                                                    \tag{H1}
$$
Here $N$ is any finite number, $a_i,h_i,\tau_i$ are real analytic germs in $u$ at zero, and the $b_i$ are arbitrary formal real series. Each term is one of the following:

* $h_i(u)=c_i u^{\beta_i}+O(u^{\beta_i+1})$ with $c_i>0$ and an integer $\beta_i\ge2$, and $\tau_i=O(u^2)$;
* $h_i=\tau_i=0$.

The exponential means formal expansion in $u$. At each power only finitely many differentiations of a formal series occur. The hypotheses allow any actual smooth changes with the same jet subject to (A2), including changes arbitrarily close to the initial point. There need not be a Gaussian convolution formula on **any** real interval of the actual wall.

**Theorem.** Under these hypotheses the physical far fields differ. In particular the actual scalar mirror condition (1) cannot hold. No known nonzero reading or compact auxiliary representative is used. The proof will show that a true match forces the wall on the exposed side to follow an analytic continuation whose seam must contain the entire prescribed curve.

A simple consequence for (J1) is worth separating. Near a straight portion of the seam take a fixed scale and write
$$
     \widehat H=u^2 e^{\mu u^2\partial_s^2}B(s)
                   +u^3 e^{\mu u^2\partial_s^2}C(s)
                   +u^3 e^{2\mu u^2\partial_s^2}D(s),
                      \qquad \mu>0 .                              \tag{H2}
$$
Scale factors are absorbed into $B,C,D,\mu$. These three formal series are free, including the case where their values on a full periodic seam are not prescribed. They can produce infinite rank even after deletion of any zero-density set of transverse coefficients. Nevertheless the theorem applies. If (H2) is given on an actual local positive strip by periodic heat convolutions, there is an even shorter obstruction, with no (A2), in §7.

## 2. What can be read from the formal equations

Suppose there were a match. Apply (A7), whose proof does not use (A3). We may take
$$
   \max\{\pi/4,\pi/(2\alpha)\}<\psi<\pi/2
$$
by the free choice of strictly smaller normal angles in §§3–4 there. The true exposed $H$ extends to
$$
   0<|u|<r_*,\qquad |\arg u|<\psi,\qquad |s|<b |u|.                 \tag{H3}
$$
It has the exponential approximant comparison there on smaller sectors and cones with $B_l=T_{2^l-1}H$ at scales $\rho_l=\delta(2^l\log(e+2^l))^{-1/\alpha}$. Throughout the proof smaller angles can still be taken greater than both thresholds. The letter $B_l$ here denotes Taylor polynomials and has no connection to the free datum $B$ in (H2).

We use the following consequence. Any linear differential expression in $H$ of finite order with analytic coefficients in $u,s$ and finite-order poles allowed at $u=0$ vanishes on a smaller cone if its full formal Laurent series is zero. First multiply away the poles. On $|u|\asymp\rho_l$ every fixed derivative error relative to the approximants still costs $O(e^{-c 2^l})$ by interior Cauchy. The expression built from the approximants is holomorphic and polynomially bounded in $\rho_l^{-1}$ on a full disk about zero whose radius is a sufficiently large fixed multiple of $\rho_l$ by (A5). Its Taylor series vanishes through degree $2^l-C$ by the formal identity. The geometric tail bound on the smaller cone gives the same exponential error. The argument at the end of §4 of **edge-sharp-sparse.md** on lines $s=\sigma u$, with $\sigma$ in a small real interval, forces exact zero. Holomorphic continuation gives the identity in the complex cone. Further, for any such meromorphic differential expression whose formal result contains no negative powers of $u$, it and each fixed derivative have the ordinary bounded fixed-order asymptotic expansion on a smaller cone. This follows by expanding the numerator to a sufficiently high fixed order, then dividing by the fixed power of $u$ at $|s|\le b'|u|$. No convergence at the vertex is needed.

Write $T=H/u^2$ on this sector. For (H2) alone the extraction can be done in three lines. Use $L_j=\partial_u-2j\mu u\,\partial_s^2$, $j=1,2$. Put
$$
       Z=\frac{(3-uL_2)L_1^2 T}{12\mu u},\qquad
       R=T_{ss}-uZ,\qquad C_*=L_1R,\qquad B_*=R-uC_* .
$$
The first $L_1^2$ gives formally $6\mu u D_*+4\mu^2 u^3\partial_s^2D_*$ with $D_*=e^{2\mu u^2\partial_s^2}D''$. Thus $Z$ has formal expansion $D_*$, and $C_*,B_*$ respectively the heat evolutions of $C'',B''$ with first diffusivity. It follows by the preceding argument that $L_2Z=L_1C_*=L_1B_*=0$ exactly. Moreover $T_{ss}=B_*+uC_*+uZ$. This illustrates why independent longitudinal inputs and two different heat scales do not remove the obstruction.

## 3. Extraction for arbitrary finite lists

Let $D=\partial_s$ and write $E_i=\exp(h_i D^2+\tau_i D)$ at the formal level. Drop zero amplitudes and, within each group of equal pairs $(h_i,\tau_i)$, reduce the $a_i$ to a basis over the real constants by combining the $b_i$. If nothing remains then $T=0$ by §2, and the argument of §6 below applies directly.

Use a parameter $\zeta$ and form the square matrix
$$
   M_{ri}(u,\zeta)=e^{-\Theta_i}
                      \partial_u^r(a_i(u)e^{\Theta_i}),\qquad
   \Theta_i=h_i(u)\zeta^2+\tau_i(u)\zeta,\qquad 0\le r<N .
$$
The entries are polynomials in $\zeta$ with analytic coefficients in $u$. Its determinant $q(u,\zeta)$ is not identically zero. For the verification, evaluate $a_i(u)e^{\Theta_i}$ at $N$ real arguments $u_l$ near zero and expand the determinant by assigning subsets of rows to the groups of equal pairs. Each coefficient of the resulting exponentials is up to sign the product of evaluation determinants of independent amplitudes on the assigned subsets. These products are not identically zero in $(u_1,\ldots,u_N)$, by independence within each group. Two different assignments give distinct pairs of exponent coefficients as analytic germs in those real arguments: vary a row with different groups, using that the germs have zero constant terms and at least one difference is nonconstant. Thus one can choose the $u_l$ making all coefficients nonzero and all exponent pairs distinct. The determinant as a function of real $\zeta$ is then nonzero for sufficiently large positive $\zeta$, by the largest quadratic coefficient and then largest linear one. For one such $\zeta$ the analytic columns are independent as functions of $u$. Their Wronskian is nonzero as a germ, since constant column operations reduce them to distinct leading Taylor orders and the leading Wronskian contains the Vandermonde determinant of those orders. Removing the nonvanishing exponentials gives the assertion about $q$.

Apply the adjugate of $M(u,D)$ to the column of the first $N$ derivatives of $T$, beginning at order zero. The resulting actual functions $Y_i$ have formal series
$$
          \widehat Y_i=q(u,D) E_i b_i .
$$
This use of the adjugate is over commuting polynomials in $D$ with coefficients in $u$. No $u$ derivative acts on the matrix in this multiplication. Choose a basis $p_1(u),\ldots,p_m(u)$ of the coefficient functions of $q$ and write
$$
               q(u,\zeta)=\sum_{l=1}^m p_l(u)Q_l(\zeta).
$$
Each $Q_l$ is a nonzero constant-coefficient polynomial. Set $L_i=\partial_u-h_i'(u)D^2-\tau_i'(u)D$ for this general list. Taking $L_i^rY_i$ for $0\le r<m$ yields formally
$$
                    \sum_l p_l^{(r)}(u) E_i Q_l(D)b_i .
$$
The analytic matrix $[p_l^{(r)}(u)]$ has nonzero Wronskian germ by the same leading-order argument. It is invertible in a small punctured disk with inverse meromorphic at zero. Use this inverse to recover actual functions $G_{i,l}$ with formal expansions $E_i Q_l(D)b_i$.

Fix any one $l$ and write $G_i=G_{i,l},\ Q=Q_l$. The conclusions of §2 are now
$$
                 L_i G_i=0,\qquad
                    Q(D)T=\sum_i a_i(u)G_i                       \tag{H4}
$$
on a common smaller sector (H3). In particular $T$ and all $G_i$ with all fixed derivatives are bounded on still smaller such sectors by their formal expansions without negative powers. The extraction makes no analytic claim about any of the original formal inputs $b_i$.

## 4. A local heat solution in a wide sector gives a continuation along the whole real line

Take one $G=G_i$ with $h=h_i\ne0$ in (H4). We prove that for sufficiently small positive $u$ it extends to **every** real $s$ by a single formula, jointly real analytic for $u>0$ and locally uniformly bounded as $u\downarrow0$ on compact real $s$ intervals. This step uses the sector wider than $\pi/4$ in half-angle, not just smoothness and the real heat equation.

Write $\beta=\beta_i$, $\tau=\tau_i$ and make the analytic change
$$
      v=(4h(u))^{1/\beta},\qquad
          W(v,s)=G(u,s-\tau(u)).
$$
The positive-root germ has nonzero derivative at zero. Because $\tau=O(u^2)$, $W$ and its fixed derivatives are bounded on a cone as in (H3) in $v,s$ after a fixed shrink. We still have an angle $\psi'>\pi/(2\beta)$. There
$$
             W_v=\tfrac{\beta}{4}v^{\beta-1} W_{ss} .
$$
Set $z=v^{-\beta}$ with inverse $v=z^{-1/\beta}$ on a sector $|z|>R,\ |\arg z|<\theta$ with $\pi/2<\theta<\min(\pi,\beta\psi')$. Use principal powers there. The two functions
$$
   A(z)=\sqrt\pi\,z^{-1/2} W(z^{-1/\beta},0),\qquad
   B(z)=\frac{\sqrt\pi}{2}z^{-3/2}\, W_s(z^{-1/\beta},0)
$$
are holomorphic there with bounds $C|z|^{-1/2}$ and $C|z|^{-3/2}$, respectively.

Choose $\pi/2<\theta'<\theta$ and $R'>R$. Let $\Gamma$ consist of the incoming ray of angle $-\theta'$ from infinity to $R'$, the counterclockwise arc of that radius to angle $\theta'$, and the outgoing ray to infinity. For $t>0$ define
$$
       A_0(t)=\frac{1}{2\pi i}\int_\Gamma e^{zt}A(z)\,dz,\qquad
       B_0(t)=\frac{1}{2\pi i}\int_\Gamma e^{zt}B(z)\,dz .
$$
These converge absolutely. Along the rays $\Re z\le-c|z|$, whence
$$
       |A_0(t)|\le C(t^{-1/2}+e^{R't}),\qquad
       |B_0(t)|\le C(1+e^{R't}).
$$
For real $p>R'$ their Laplace transforms are $A(p),B(p)$. Indeed Fubini is justified by the additional denominator $p-\Re z$ and the estimates above. Integrating $A(z)/(p-z)$ or $B(z)/(p-z)$ along $\Gamma$ and closing clockwise on the outer sector arc gives the respective value at $p$, since the outer integral tends to zero.

Define on the real line, for $y\ne0$,
$$
         g(y)=|y| A_0(y^2)+\operatorname{sgn}(y)B_0(y^2).
$$
Its value at zero is immaterial. It is locally bounded with $|g(y)|\le C e^{C_1 y^2}$. For all small positive $v$ and $p=v^{-\beta}>C_1+R'$ set
$$
          W_*(v,s)=\sqrt{p/\pi}\int_{\mathbb R}e^{-p(s-y)^2}g(y)\,dy .
                                                                    \tag{H5}
$$
This function is entire in $s$ and jointly analytic locally around each positive $v$ and each real $s$. It solves the heat equation above by Gaussian differentiation. For real $s$ in compact intervals its values stay bounded as $v\downarrow0$, by completing the square against the growth bound on $g$. At $s=0$ the substitution $t=y^2$ gives
$$
 \begin{split}
   W_*(v,0)&=\sqrt{p/\pi}\int_0^\infty e^{-pt}A_0(t)\,dt=W(v,0),\\
   (W_*)_s(v,0)&=2p\sqrt{p/\pi}\int_0^\infty e^{-pt}B_0(t)\,dt=W_s(v,0).
 \end{split}
$$
For example, the even part in the first integral is
$[g(\sqrt t)+g(-\sqrt t)]/(2\sqrt t)=A_0(t)$, and the odd part used by the derivative is
$[g(\sqrt t)-g(-\sqrt t)]/2=B_0(t)$. Thus all $s$ derivatives at zero agree by recursion from the heat equation at positive $v$. Analyticity gives equality in a real cone. Undoing the change of coordinates gives the required continuation $G_i^*(u,s)=W_*((4h_i(u))^{1/\beta_i},s+\tau_i(u))$. In particular the argument recovers the solution from its two axial traces alone. It does not impose that the original formal data had a converging Taylor expansion, nor does it invoke a uniqueness theorem for globally unconstrained solutions of the real heat Cauchy problem.

## 5. Reconstructing the graph, including the zero-time terms

For $h_i=\tau_i=0$ in (H4), $G_i$ is independent of $u$ in the cone. It is the restriction of an analytic function of $s$ near zero, by evaluating at a fixed positive $u$ with a short $s$ interval. Denote this function by $g_i^0(s)$. These terms may initially have unknown singularities along the real line.

Solve the ordinary constant-coefficient equation in $s$
$$
       Q(\partial_s)T_*(u,s)=
                   \sum_{i:\, h_i\ne0} a_i(u)G_i^*(u,s)
$$
with the $s$ derivatives at $s=0$ of orders $0,\ldots,\deg Q-1$ taken from $T(u,0)$ and its $s$ derivatives. These are bounded by §3 and analytic for small positive $u$. For degree zero use division by the constant. The solution is jointly real analytic for small positive $u$ and every real $s$, and bounded on compact real $s$ intervals uniformly as $u\to0$. For positive degree this follows by the first-order system with a fixed matrix, its matrix exponential and an integral from zero to $s$ of the analytic right side, whose uniform bounds were proved in §4. Likewise solve $Q(\partial_s)g_i^*(s)=g_i^0(s)$ locally for the zero-time terms with zero initial data up to degree $\deg Q-1$. Hence on a small positive cone we have exactly
$$
      H(u,s)=u^2\left[T_*(u,s)
              +\sum_{i:\,h_i=0}a_i(u)g_i^*(s)\right].             \tag{H6}
$$
Analyticity of the equation in $s$ and its two sets of matching Cauchy data in the preceding sections were essential here. Smooth flat discrepancies cannot simply be discarded.

The last sum is absent for (H2). When present its coefficient functions $a_i$ are independent analytic germs by the first reduction in §3. They admit an invertible evaluation matrix at suitable positive $u_i$ in **every** sufficiently small open positive interval. This follows because dependence on such an interval would give dependence of germs. The finite list of $g_i^*$ can therefore be continued across any finite endpoint of an actual interval of agreement by the argument below.

## 6. Transversality and the endpoint

Denote the right side of (H6) by $H_*$. It is $O(u^2)$ on compact $s$ intervals of definition. In the true local graph chart $|\partial_u H|<1/2$ we have exposure of the $A$ wall precisely on the side $u>H(u,s)$: the difference $u-H(H(u,s),s)$ has the sign of $u-H(u,s)$ by the mean value theorem. The local common side is visible by hypothesis. Start on the positive cone at $s=0$ and continue (H6) for fixed sufficiently small positive $u$. The true graph is analytic on the exposed side by §2 of **edge-sharp-sparse.md**. As long as agreement holds the strict inequality $|H_*|<u/2$ gives exposure, so agreement extends on a whole small real $s$ interval. Thus by smooth one-sided limits $H(0,s)=\partial_u H(0,s)=0$ on this interval. The true mirror seam therefore contains that segment of $\gamma$ and the two walls remain perpendicular there.

Continue the interval along $\gamma$. Suppose a first finite endpoint $s_0$ is reached. By compactness of the walls, continuity of their normals and the formula for the chart, both walls still pass through $\gamma(s_0)$ with the specified perpendicular normals. The local common wedge at this point is connected by transversality and intersects preceding unbounded-component wedges. Thus it is still visible. Take a small common graph rectangle about $(0,s_0)$ with the derivative bound above. On the incoming side of $s_0$ in this rectangle, $H(0,s)=\partial_u H(0,s)=0$, so for a uniform interval of small positive $u$ these columns are exposed. For each such incoming $s$, (H6) extends in $u$ up to the common smaller upper bound by analyticity, starting from its prior local equality near zero.

When there are zero-time terms, evaluate at the fixed positive $u_i$ of §5 in this rectangle. At those points $H(u_i,s)$ is exposed also near $s_0$ by the same strict exposure at $s_0$, so it is analytic in $s$ there. Solve the fixed evaluation system using $H(u_i,s)/u_i^2-T_*(u_i,s)$ to extend all the $g_i^*(s)$ analytically across $s_0$. The right side of (H6) is now defined and $O(u^2)$ on a neighborhood of $s_0$, as it already is if the last sum is absent. Starting at an incoming $s$, the same continuation at fixed positive $u$ as above proves (H6) beyond $s_0$. The verified seam and its normals extend, a contradiction. Since $\gamma$ has unbounded image, the compact physical wall cannot contain it all. This proves the theorem.

## 7. Consequences for the three local profiles, and limits of the result

For the actual (J1) at a straight center segment, on the wall one takes the argument $a=0$ of the displacement and $\rho=|u|$ with the cutoff one. At every fixed positive $u$ the three heat convolutions of the smooth periodic data are real analytic in $(u,s)$ and defined for **all real $s$**, by the Gaussian Fourier multipliers. They are bounded as $u\downarrow0$ by the sup norms of their initial data, either by the periodized Gaussian kernel of mass one or by absolute convergence of the smooth Fourier series. Their formula in the straight coordinates therefore directly gives (H6) with a bounded parenthesis, without any use of (A2). It suffices that the actual graph agree with it on a local positive cone. In continuing this formula outside the initially straight segment we use the **straight** parametrization $\gamma(s)=P+s e_s$ and the analytic continuation of the functions of their real parameter. No supposition is made that a bent reference curve used elsewhere in the design has that parametrization. The physical graph is forced to agree by the open-sheet continuation in §6 if there were a match. Thus changing all the other parts of the seam, the spectrum, or the real pressure phase and sign does not enable this particular straight-center formula to match. The same conclusion holds for (H1) with merely formal equality under the one-point estimate. In the latter case the rest of the wall can even have been changed at arbitrarily small positive distances from the center.

The infinite-rank aspect is real. For example choose only $B$ in (H2), periodic analytic with nonzero Fourier coefficients at every positive frequency, such as $\sum_{m\ge1} e^{-m^2}\cos(ms)$. The even transverse rows include constant nonzero multiples of $B^{(2l)}(s)$, $l\ge0$. Every finite list is independent by analyticity and the Fourier coefficients, since a polynomial with infinitely many roots is zero. Hence deleting a zero-density set still leaves infinite rank. Such a profile is outside the rank hypothesis (A3). It need not have zero Gaussian curvature on the exposed side: for the example $H_{uu}H_{ss}-H_{us}^2=(2 B B''-4(B')^2)u^2+O(u^4)$ and the coefficient at $s=0$ is negative. This is a comparison of the mathematical hypotheses, not a claim of having passed every earlier contact or physical test.

No assumption is made on the fields in any hidden common component. The conclusion uses true matching to get (A4), a nonzero Dirichlet solution and the analytic exposed side. As such it also applies to nonzero matching pairs with other illuminations when those local physical hypotheses hold. It does not distinguish the original incident atom from a mixed illumination on the strength of the local calculation alone. In particular no new no-go assertion about the mixed chambers away from these hypotheses follows. A generally varying wall may have no representation (H1). A closed analytic reference curve need not extend to an unbounded image, and the compactness contradiction would then be unavailable. These restrictions are essential to the scope of this argument.
