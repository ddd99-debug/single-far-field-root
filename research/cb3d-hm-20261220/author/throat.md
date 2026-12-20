# A shrinking connection to a large overhanging hidden chamber

HM author proof. This experiment removes the positive graph condition. A large resonator can expand sideways from a small circular mouth, without any lower bound for the detuning of any of its eigenvalues. The proposed way of producing the missing far pressure is to amplify high angular orders in that resonator. We prove an obstruction for a nondegenerate connection, with the actual wave and all orders present. The essential estimates are on the two sides together. Neither a simple ground mode, positivity of the mouth data, nor a finite list of internal modes is assumed.

## 1. Statement

Use $X=(x,u)$, $M(x,u)=(-x,u)$, $k=1$, $p=e^{iz}$ and the original smooth physical problem. Write $B_r$ for balls centered at zero. Consider a sequence of legal materials $A_j$ and their reflections with $\epsilon_j\downarrow0$. The following hypotheses describe the experiment. For brevity write $\epsilon$ for $\epsilon_j$.

* In $x<0$ the entire closed material is contained in $B_{L\epsilon}$, with $L$ fixed. All plane points $x=0$, $|u|>L\epsilon$ lie in the unbounded joint fluid $E_j$.
* A positive chamber $C_j\subset\{x>0\}$ is bounded by a genuine own Dirichlet wall and an open window $I_j\subset\{x=0\}\cap B_{L\epsilon}$. Its reflection $M C_j$ lies in bounded joint fluid. Use the connected open mixed domain
$$
 \mathcal D_j=(G_{A_j}\cap\{x<0\})\cup I_j\cup C_j.
$$
Its boundary apart from edges consists of real wall and exterior mirror plane in $E_j$. On its positive side it is exactly the chamber. Assume it is Lipschitz for each $j$ with the stated piecewise smooth boundary, with no uniform chart bounds needed. A finite number of window pieces is allowed under these hypotheses. The incidence is tangent, with its coefficient fixed.
* The $C_j$ lie in a common ball and converge to a bounded connected open $C\subset\{x>0\}$ touching zero, with boundary of measure zero and smooth boundary near zero. Here convergence means every compact subset of $C$ is eventually contained in $C_j$, every compact subset outside $\bar C$ eventually missed. At intermediate scales $r_j\to0$ with $r_j/\epsilon_j\to\infty$, the rescalings $C_j/r_j$ eventually contain every compact subset of $x>0$.
* At the connection scale, on every subsequence one can extract a further subsequence with $\mathcal D_j/\epsilon_j$ converging on compact sets in the same sense to a connected open domain $D_*$ with boundary of measure zero. In particular this domain contains the negative half-space outside the fixed ball and a genuine path from the opening to it whenever the positive part survives. No convergence of normal derivatives on any moving wall is assumed.

**Theorem.** At most finitely many of these materials satisfy $F_{A_j}=F_{M A_j}$ at the specified illumination. The rest of the exposed wall may be chosen anew with each chamber, with no common upper bound on its size. Reflection in $y$ is not required. The proof in fact only needs an open cone of rays in $x<0$ that start their terminal exterior segments at exposed points a fixed distance from the origin. The large hidden chamber supplies this cone automatically.

The limiting cavity can have a Dirichlet eigenvalue at exactly one with arbitrary multiplicity. Both a diverging true internal amplitude and an arbitrarily tuned perturbation splitting those eigenvalues are allowed. A chamber separated from the window by an additional vanishing passage need not satisfy the compactness hypotheses. The theorem is not a statement about every finite opening.

## 2. The real experiment and normalization

Assume a matching subsequence. Write $U=U_{A_j}$ restricted to $\mathcal D_j$. On the plane boundary we have $U_x=0$ by covariance, exterior uniqueness and continuation in $E_j$. On the window we use the actual restriction, with no boundary, source or reflection condition. The weak Helmholtz equation on this domain has homogeneous Dirichlet data on the real wall and homogeneous Neumann on the plane. Indeed the true solution is smooth up to the own wall, including its edges with the cutting plane. There are no edge fluxes. Outside $B_{L\epsilon}$ reflect the negative solution evenly. The result is a full exterior solution $\mathcal U=p+v$ with $v$ outgoing. At the end it is exactly the true total, by evenness on $E_j$. At intermediate radii it need not be the positive chamber field.

Take $R>4$ large enough that all $C_j\subset B_{R/4}$. Normalize by
$$
 N=1+\|U\|_{L^2(\mathcal D_j\cap B_R)},\qquad
 \tau=1/N,\quad u_j=\tau U,\qquad \mathcal U_j=\tau\mathcal U .
$$
The normalized fields have a common local energy bound inside $B_R$. For radial compactly supported smooth cutoffs $\chi$ the precise estimate follows from
$$
 \int_{\mathcal D_j}|\nabla(\chi u_j)|^2
     =\int_{\mathcal D_j}(\chi^2+|\nabla\chi|^2)|u_j|^2 .          \tag{H1}
$$
This also holds after dilation by $r$ with the first term on the right multiplied by $r^2$. Crucially the $H^1$ functions on each **open half-ball** can separately be extended by zero across missing regions: every internal boundary of either half is Dirichlet. This follows by zero trace on open wall pieces or by slicing away from $x=0$ and using the norm bound. No cost is incurred by rapid changes of wall normals. The two extensions across the separate halves need not agree on the plane away from the aperture.

In the fixed full annulus $R/2<|X|<3R/4$, $\mathcal U_j$ has bounded $L^2$ norm by reflection. By interior estimates the scattered Cauchy data on a middle sphere are uniformly bounded in all fixed smooth norms. The outgoing Green formula then gives common bounds and compactness on any fixed larger annulus separated from that sphere, in particular across radius $R$. Write $f_j$ for the FF4 of $\mathcal U_j-\tau p$. It follows that $\|f_j\|_\infty\le C$. The genuine optical flux gives
$$
                 \|f_j\|_2^2=16\pi^2\,\tau\,\Im f_j(e_3)
                              \le C\tau .                       \tag{H2}
$$
Indeed the imaginary energy flux of the total is zero on a large sphere. The pure scattered term contributes $\|f_j\|_2^2/(16\pi^2)$ in the limit. The cross term in the imaginary part is $\tau$ times the imaginary part of $\int(\bar p\,\partial_r v_j-v_j\partial_r\bar p)$, equal to $-\tau\Im f_j(e_3)$ by the outgoing Green formula with $v_j=\mathcal U_j-\tau p$. The pure plane has zero net imaginary flux. This uses exactly the one prescribed plane.

## 3. Propagation from both ends to the window

We prove that $N$ grows at most polynomially in $1/\epsilon$. Otherwise take a subsequence with $\tau=o(\epsilon^q)$ for every fixed $q>0$. This follows by successively violating bounds with increasing integer exponents. By (H1), compact embedding on fixed half-balls and the exterior compactness above, the two zero extensions converge along a further subsequence strongly in $L^2$ in the halves of $B_R$, weakly in $H^1$ locally through the plane on each side separately. Their combined limiting norm is one. On the negative side the limit vanishes. For every annulus away from zero the full even reflection there solves Helmholtz, and on the free end the limit is outgoing with zero far field by (H2) and the converging Green data. Exterior uniqueness and continuation prove the assertion. On the positive side the limit $u_*$ is supported in $\bar C$ and solves Helmholtz in $C$. The boundary has measure zero. Thus $u_*$ is nonzero in $C$ and, by connectedness and $0\in\bar C$, has positive volume norm in every ball about zero.

Put
$$
 H_j(r)=r^{-3}\int_{\mathcal D_j\cap B_r}|u_j|^2.
$$
The norms are strictly positive by continuation. We will use a threshold $K=2^{2m+1}$, $m$ a nonnegative integer. We first justify the following propagation rule, for **each** fixed $K$ of this form. For all sufficiently large $j$, all $r$ with $L_K\epsilon_j\le r\le\delta_K$, and fixed constants $L_K,\delta_K>0$,
$$
 H_j(2r)\le K H_j(r)\quad\Longrightarrow\quad
                   H_j(r)\le K H_j(r/2).                         \tag{H3}
$$
If false we can extract $r=r_j\to0$ with $r/\epsilon_j\to\infty$ violating it. Divide $u_j(r X)$ by $H_j(r)^{1/2}$. Its squared norm on $B_1$ is one and on $B_2$ is at most $8K$. By (H1) the separate zero extensions converge along a subsequence strongly in $L^2$ and weakly in $H^1$ on each smaller half-ball. The limits are harmonic, by the intermediate-scale hypothesis. The positive limit has zero trace on the plane outside the origin, hence a.e. on the plane, because its only possible nonzero trace lay in the shrinking window. The negative one satisfies homogeneous Neumann on that plane away from zero. The odd extension of the former and even extension of the latter are harmonic in the full ball. For the latter the point is removable in energy, by using cutoffs zero in radius $\eta$ and one beyond $2\eta$ with gradient norm $O(\sqrt\eta)$ in $L^2$.

The limiting normalized volume function has the form
$$
 H(s)=\sum_{l\ge0} c_l s^{2l},\qquad c_l\ge0,\quad
 H(1)=1,\quad H(2)\le K,\quad H(1/2)\le 1/K .
$$
Indeed use the homogeneous harmonic expansions of both extensions and orthogonality on spheres, taking half of each squared volume. The endpoint bound at two follows by monotone passage for the volume integrals. But $H(2)H(1/2)\ge H(1)^2$ with equality only for a single degree. Its ratio $2^{2l}$ cannot equal $K$. This proves (H3).

It matters how the starting radius for (H3) is chosen. The limiting positive field has zero trace through the smooth boundary near zero. Indeed its half-space extension by zero across the plane belongs locally to $H^1$ since its trace on the plane vanishes off zero by the aperture condition. It is zero outside $\bar C$, so has zero trace on the smooth boundary. By smooth Dirichlet regularity and the finite-order argument of rim-moments.md §5, its first nonzero homogeneous Taylor term has some finite degree $m$ there. Thus its normalized squared volume ratio at radii $2r,r$ tends to $2^{2m}$, by scaling the smooth boundary to a half-space. Choose $K=2^{2m+1}$ first, then a fixed $r_1\le\delta_K$ so small that the limiting ratio is strictly below $K$. Strong convergence now supplies the premise of (H3) at $r_1$ with $H_j(r_1)$ bounded below.

Iterate dyadically until $s_j\in[L_K\epsilon_j,2L_K\epsilon_j)$, increasing $L_K>2L+2$ beforehand. This gives
$$
 H_j(s_j)\ge c\epsilon_j^{2m+1},\qquad
 H_j(2^q s_j)\le K^q H_j(s_j)
$$
for every fixed nonnegative integer $q$ and all sufficiently large $j$. Consequently
$$
                 V_j(X)=u_j(s_j X)/\sqrt{H_j(s_j)}
$$
has local energy bounds by (H1), and strong local $L^2$ compactness on each side separately. Pass to a limit with $s_j/\epsilon_j\to b\in[L_K,2L_K]$. By core convergence the two limiting halves define one harmonic function on $D_*/b$ and are zero off its closure. To see the assertion on paths crossing the plane, use the equation on balls compactly contained in the limiting domain, which after rescaling are eventually true fluid balls, with no cut across the window. The boundary of $D_*/b$ is volume null. The limit has squared norm one on $B_1$.

On the negative side, well outside the rescaled core, extend evenly. Every fixed spherical coefficient of the limit is zero. Indeed the incident term is $O(\tau/\sqrt{H_j(s_j)})$ and the order $l$ outgoing term at fixed large scaled radius $\rho$ is at most
$$
           C(l,\rho)\frac{\sqrt{\tau}}{\sqrt{H_j(s_j)}}s_j^{-l-1}
$$
by (H2), the outgoing spherical Hankel form and its pole of order $l+1$. These bounds tend to zero for each fixed $l$, and the fields converge smoothly on compact exterior annuli by interior estimates. Completeness on spheres proves vanishing there. The negative open set and the normalized part in $B_1$ are in **one** connected limiting domain. Continuation gives a contradiction. This proves that for some finite $P,C_1$ along the matching sequence,
$$
                            N\le C_1\epsilon^{-P}.                \tag{H4}
$$
This is not an assumption that the physical input has moderate cost. In particular destructive interference of several real chamber modes was allowed throughout the proof.

## 4. The entire tail and a visible projected zero

We now use the original, unnormalized wave. On a full sphere of some radius $s\in[2L'\epsilon,3L'\epsilon]$, $L'=\max(1,L)$, the scattered wave satisfies
$$
                  \|v(s\,\cdot)\|_{L^2(S^2)}\le C\epsilon^{-P-3/2}
$$
by averaging the squared norm over the shell. Let $v_l$ denote the orthogonal angular block. For $r\ge s$ it is $v_l(s)$ times $h_l^{(1)}(r)/h_l^{(1)}(s)$. Uniformly for $r\ge\rho_0>0$, $s$ small enough,
$$
 r\left|h_l^{(1)}(r)/h_l^{(1)}(s)\right|
                    \le C_{\rho_0}s(s/\rho_0)^l .                \tag{H5}
$$
To check it, use the finite outgoing expansion
$$
 h_l^{(1)}(r)=(-i)^{l+1}\frac{e^{ir}}r
      \sum_{q=0}^l\frac{(l+q)!}{q!(l-q)!}\left(\frac i{2r}\right)^q .
$$
It follows by substitution and outgoing normalization. At $\rho_0$ the sum of absolute values divided by the last absolute term is at most $e^{2\rho_0}$, by comparing the term of index $l-j$ to the last with factor at most $(2\rho_0)^j/j!$. For $r\ge\rho_0$ use the same majorant at $\rho_0$ and at $s$ use the reverse triangle inequality with $e^{2s}-1\le1/2$. This proves (H5), including the estimate after passing to far coefficients.

By the degree-$l$ addition formula, point evaluation in an angular block costs $\sqrt{(2l+1)/(4\pi)}$. Fix an integer $m_0>P+1$. Summing (H5) shows that the tail $l>m_0$ of $r v$ tends uniformly to zero on $r\ge\rho_0$. The corresponding FF4 tail tends uniformly to zero too. If $F$ is the unnormalized FF4, (H2) after undoing the normalization gives
$$
     \|F\|_2^2 \le 16\pi^2 |F(e_3)|
                     \le C_{m_0}\|F\|_2+o(1).
$$
Here the last estimate uses the fixed low orders and the complete tail bound. Thus the low coefficients are bounded and can be taken convergent. On every $r\ge\rho_0$ we have a uniform limit for $r e^{-ir}v$, given by a fixed finite outgoing multipole. In particular the physical totals are uniformly bounded away from zero at all sufficiently large radii independently of the size of the rest of the original bodies, on this even exterior continuation.

Choose a closed ball of positive radius compactly inside $MC$ in $x<0$. It is eventually in the hidden fluid. A fixed nonempty open cone of directions $\omega$ through this ball, shrunk slightly, meets it at radii bounded away from zero and has $\omega_x$ bounded strictly below zero. Along each ray starting in the ball the last exit from $\overline{M A_j}$ lies on a real exposed wall in $G_{A_j}$. Indeed $A_j$ is absent from that part of $x<0$, the start is outside the unbounded fluid component and the final half-ray lies in $E_j$. By continuity at that exit and equality in $E_j$ the true $U$ is zero. These points have radii in a common compact interval in $(0,\infty)$ by the preceding estimate. Thus for **every** direction in the open cone the limiting field has a real zero in that interval. Subsequence extraction for the radius may depend on the direction. The limiting field does not.

## 5. Why a point multipole cannot do this for the unit plane

This special single-center argument is included to avoid importing the stronger several-center result R132. Write the limiting total as
$$
        e^{ir\omega_z}+e^{ir}P(1/r,\omega),
$$
with a polynomial $P$ having no constant term in $1/r$. At a real zero the polynomial $P\bar P-1$ in $s=1/r$ vanishes, with conjugation on the coefficients only. Its constant term is $-1$. On a smaller open cone one obtains a positive algebraic real analytic branch $s(\omega)$ with the full zero condition. Indeed use stereographic coordinates, take the square-free part over the rational function field and avoid poles, leading-coefficient zeros and discriminant zeros. Locally the finitely many real positive roots are then separated analytic functions. The finitely many closed zero sets for the full complex equation on them cover a real open set, so one has interior. The polynomial cannot be constant over the function field by the existence of zeros.

On this branch $e^{i(r\omega_z-r)}=-P$ is algebraic along every small generic coordinate line. Thus $r(\omega_z-1)$ is constant. For if it varied, choose a line where it varies and all algebraic relations specialize nontrivially. A nonconstant algebraic function $f$ of the line parameter makes that parameter algebraic over $\mathbb C(f)$ by the very polynomial relation. Therefore $e^{if}$ would be algebraic over $\mathbb C(f)$. Clearing denominators gives a nonzero polynomial relation for $e^{iz}$ in the variable $z$ on an interval, hence everywhere, impossible by sending $z$ to negative imaginary infinity and comparing the highest exponential term.

Since $\omega_x<0$ on the open cone, the constant gives $r-z=c>0$ on the resulting zero patch. This is a real open patch of a connected unbounded paraboloid avoiding zero, given by $z=(x^2+y^2-c^2)/(2c)$. Analytic continuation along it forces vanishing at arbitrarily large real distances, impossible since the scattered term decays while the incident modulus is one. This ends the contradiction and proves the theorem.

## 6. Scope of the mechanism

A standing-wave experiment may have a regular entire component vanishing on a large wall, and a different illumination need not obey (H2) with the single evaluation displayed there or the algebraic obstruction in §5. The proof uses optical flux to control **fixed orders after normalization**, connectivity to preclude superpolynomial amplification, and a separate sum for **all** remaining orders. No finite truncation represents an individual measured column. The conclusion does not extend by this argument to an extra throat degenerating inside a chamber, or to unbounded chamber scales, or to several macroscopic separated mouths. The overhanging housing in throat-geometry.md makes the two scale assumptions explicit. The same rescaling with a rotation used in geometry.md transports the conclusion to any prescribed $k,d$.
