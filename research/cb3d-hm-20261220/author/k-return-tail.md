# Which aperture tails could actually return?

HM author contribution. This uses the actual positive wall as well as the negative one. Continue with k-reentry.md and (P4), (T3) of k-price.md and k-threshold.md. Let $u=U_A$ be the true plane total, $g=u|_I$ and $h=\partial_x u|_I$. Write
$$
   \mathcal V_n=\mathcal H^*Y_n,\qquad
   e_n(s)=\operatorname{dist}_{L^2(I)}(s,\mathcal V_n) .
$$
These are **trace** approximations by the even exterior tests at the actual $K$. The tests have no budget other than the angular degree. They are not arbitrary polynomials on the disk.

## 1. Consequences

* On any of the smooth two-circle graph bodies,
$$
       e_n(g)+e_n(h)\le C e^{-c n}\quad\text{for all large }n
                \quad\Longrightarrow\quad h=0 .                      \tag{R1}
$$
At a mirror match the converse holds with rate $C(C/n)^n$. Both directions hold also for the same fixed real projection applied to the two data. Vanishing of $h$ means equality of the two true hidden branches by Cauchy uniqueness, and in the projected case means equality of the corresponding projection.
* For a polynomial lower bound on the **individual** tests put on the closed disk
$$
 b_g(u')=\tfrac12\{u(f(u'),u')+u(-f(u'),u')\},\qquad
 b_h(u')=\tfrac12\{\partial_x u(f(u'),u')+\partial_x u(-f(u'),u')\}.
$$
Here $u'=(y,z)$ denotes the planar coordinate, $f>0$ in the disk and $f<0$ on the buried annulus. These are smooth up to the inner circle by actual own-wall regularity. If $b_s$ for $s=g$ or $h$ has a nonzero finite jet at even **one** point of that circle, then
$$
                 e_n(s)\ge c(2+n)^{-C}\qquad(n\ge1).                  \tag{R2}
$$
The test works also for a fixed real projection. In particular $h$ not flat somewhere on the circle forces this lower bound on at least one datum. A nonzero value of $h$ at the circle forces it on $h$ itself.
* Suppose the lower graph is analytic on a neighborhood of the closed hidden disk, with no such hypothesis on the rest of either wall. Then $h\ne0$ forces (R2) for $s=h$ itself. In particular any true match with different hidden branches must have for its physical spherical cost in (P1)
$$
         0<A_\infty=\sup_n A_n<\infty,\qquad
         A_\infty^2-A_n^2\ge c(2+n)^{-C}.                              \tag{R3}
$$
The same conclusion holds under the stated nonzero finite jet of $b_h$ without analyticity. Conversely if the first equation is reachable with nonzero $h=L\alpha$ and has a subsequence of faster-than-every-power norm saturation, **there is no analytic positive closure of the stated kind giving the physical return**, at that fixed negative geometry. If instead the two data of the reached input have the exponential approximation in (R1), the derivative must vanish even without analyticity or that return.

Here (R3) is a lower bound on the **unpaid remainder** in approaching a finite limit. It does not claim that every sequence with such a remainder can return, or that every attainable target necessarily has fast saturation.

## 2. Why both exponentially accurate rows collapse the hidden branches

By (K4), a trace $\mathcal H^*q$ on $I$ has the even Helmholtz extension $2\overline{U_K[p_q]}$, zero at $K$. By (P4) and its proof that extension has $H^1$ norm at most $C e^{Cn}\|\mathcal H^*q\|$ on a fixed large housing for $q\in Y_n$. Applying (T3) by scaling the extension by its trace norm, for small $t$ the bound on the tube $\rho<t$ improves to
$$
       \|V\|_{H^1(\{\rho<t\}\cap G_K)}
                  \le C t^{-C} e^{C n t^\gamma}\|V|_I\|_2.             \tag{R4}
$$
This also holds when the trace is zero by uniqueness. The Euclidean distance $\rho$ is to the whole closed disk as in k-threshold.md.

Assume (R1)'s antecedent. Apply (R4) to successive differences of the extensions of the orthogonal projections of each of $g,h$ to $\mathcal V_n$. Taking $t>0$ fixed sufficiently small gives geometric convergence in $H^1$ in that tube. The limits $V_g,V_h$ are even, solve Helmholtz, vanish at the $K$ wall, and have the two indicated disk traces.

In the negative tube put $w=u-V_g$. Its disk trace vanishes. In the interior of $I$ its $x$ derivative equals $h$ and the second $x$ derivative vanishes by the equation and zero trace. Thus $\partial_x w=V_h$ by Cauchy uniqueness in the connected negative part reaching the buried $K$ wall near the disk. For this local connectivity use the paths in k-threshold.md §2 inside a smaller tube or simply work from a small disk patch to a neighboring negative graph patch. Both $w$ and $\partial_x w$ vanish on that graph patch. As the wall normal has nonzero $x$ component, the full Cauchy data there vanish. Smoothness up to the open patch follows by Dirichlet regularity. Continuation from zero on the other side shows $w=0$ there and hence throughout the component. Thus $h=0$ on an open subdisk and then everywhere by analyticity on $I$. Only the actual $u$ in $x<0$ with zero value at the buried wall was used, so the argument also applies to $W_h$ from (K3) and to fixed real projections.

At a match the even negative extension of $u$ is $W_h$. If $h=0$ this is $Z_K$. Its conjugate is an outgoing total at $K$ for an incident finite spherical measure. Indeed the zero extension of $Z_K$ is $p+\Phi^+*\lambda$ for a compact source, and
$$
      \Phi^--\Phi^+=-\frac{i}{8\pi^2}
                         \int_{S^2}e^{i\omega\cdot X}\,d\omega.
$$
Replacing the incoming kernel in the conjugate by the outgoing one leaves the conjugated plane and a smooth-density Herglotz correction. In the projected case use $\Re(\eta W_h)$. When $\Re(\eta h)=0$ the projected disk source vanishes, so the same replacement gives a true outgoing $K$ total for a finite spherical measure, including the two planes. In either case truncate the incident measure in spherical harmonics through $n$. The norm of its degree $\ell$ coefficients is at most $C\sqrt{2\ell+1}$ by the constant sum of squares of normalized harmonics. The series estimate of (P4) gives free-field error $C(C/n)^n$ on the housing, also on a surrounding sphere with one derivative by interior estimates. The direct solution bound and (K4), with conjugation and the factor two absorbed, give the asserted trace error. Reflection averaging preserves the incident symmetries. This proves the converse.

## 3. A nonflat mismatch at a smooth rim

We give details since analytic extension with a uniform radius at a merely smooth wall would be incorrect. Fix the circle point $P$ in the plane and use scaled coordinates $x=tX$, $u'=P+tY$. Let $b_s$ have a first nonzero Taylor term $B_j$ at $P$. Choose a fixed $Y_0$ strictly toward the annulus with $B_j(Y_0)\ne0$. Such a vector exists in every open outward cone. Here and below any real projection is applied consistently. Let $S_m$ be the degree $m$ Taylor polynomial of $s$ at $P$ in the original coordinates, and take the entire even Helmholtz solution
$$
      V^{(m)}(x,u')=\sum_{l=0}^\infty
            \frac{(-1)^l x^{2l}}{(2l)!}(\Delta_{u'}+1)^l S_m(u').
$$
It is entire since the numerator derivatives of this fixed polynomial grow at most polynomially in $l$ on compacts. Its jets through order $m$ at the rim agree with the even part of $u$ for $s=g$, or the even part of $u_x$ for $s=h$. This follows by the equation and its differentiated identities at the genuine smooth wall, including all one-sided limits. The even parts used here are genuine in $H$. Hence for $m\ge j$,
$$
       V^{(m)}(f(P+tY_0),P+tY_0)
                      =t^j B_j(Y_0)+O_m(t^{j+1}).                    \tag{R5}
$$
This uses the common Taylor polynomial of the graph on both sides, not analytic continuation of the physical field across the rim.

Suppose (R2) failed. As the errors are nonincreasing, there is a sequence $n\to\infty$ along which $e_n(s)$ is smaller than every power of $1/n$. Let $V_n$ be the test extensions of the best traces and set $t=(1+n)^{-1/\gamma}$ with $\gamma$ from (R4). In any fixed scaled neighborhood of $P$ outside $K$, (R4) at a fixed multiple of $t$ gives a bound $C t^{-p}$ on their scaled $H^1$ norms, for some fixed $p$. On a fixed scaled subdisk strictly on the aperture side, the $L^2$ trace error of $V_n-V^{(m)}$ is at most $C_m t^{m+1}+C t^{-1}e_n(s)$. Both are even. The scaled Cauchy estimate of (P4) and a fixed interior chain thus yield on a small fixed scaled interior ball next to the negative wall near $Y_0$
$$
         \|V_n-V^{(m)}\|_{L^2({\rm scaled\ ball})}
                         \le C_m t^{-p_1+\theta m}.                   \tag{R6}
$$
The fields in this norm are evaluated at the scaled points. Here $\theta>0,p_1$ are independent of $m$. For each fixed $m$ take $n$ sufficiently large. The ball can be chosen with any sufficiently small fixed clearance from the limiting flat face, since the chain passes through the negative fluid. We next justify taking this estimate to the wall with a further **fixed** positive interpolation exponent.

Put $F_t(Y)=t^{-1}f(P+tY)$, and let $F_{m,t}$ be the analogous polynomial using the Taylor terms of $f$ through degree $m\ge1$. On a small fixed neighborhood of $Y_0$,
$$
     \|F_t-F_{m,t}\|_{C^1}\le C_m t^m.
$$
On a larger fixed complex ball the polynomial $F_{m,t}$ approaches the linear tangent graph with every fixed derivative, for each fixed $m$ as $t\to0$. In particular the analytic bounds below can use the same radii and coefficient bounds for all $m$, by taking $t$ sufficiently small depending on $m$.

Use a fixed half-ball in $(\sigma,Y)$ centered at $(0,Y_0)$ with $\sigma<0$, small enough to stay in the annular patch. Pull $V_n$ back by $X=F_t(Y)+\sigma$ and call it $v_n$. Its equation has mass $t^2$ and principal matrix, in derivative order $(\sigma,Y)$,
$$
 A(F)=\begin{pmatrix}1+|\nabla F|^2&-\nabla F^\top\\
                          -\nabla F&{\bf 1}_2\end{pmatrix}
$$
in divergence form. It vanishes on the flat face. Let $\widehat v_n$ solve the problem with $F_{m,t}$ in place of $F_t$ and the same full boundary values on the half-ball. For small $t$ the Dirichlet form is uniformly coercive on the difference space by Poincaré. The two matrices differ by $O_m(t^m)$, so
$$
    \|\widehat v_n\|_{H^1}\le C t^{-p},\qquad
    \|\widehat v_n-v_n\|_{H^1}\le C_m t^{m-p}.                        \tag{R7}
$$

Here is the uniform analytic collar for this **polynomial replacement**. A solution $v$ with zero flat value and $H^1$ norm $M$ in that half-ball has, on a smaller fixed half-ball, tangential bounds
$$
        \|\partial_Y^\alpha v\|_{H^1}
                     \le C M E^{|\alpha|}|\alpha|!.
$$
Indeed translate the tangential variable by a small parameter times a smooth cutoff, one on the smaller half-ball and supported away from the spherical side. Real translations preserve the flat face, and the pulled-back boundary data are fixed. The transformed form depends holomorphically on that parameter on a fixed small complex ball by the uniform complex coefficient bounds and the inverse Jacobian series. Invert on the zero-trace space by the uniformly convergent operator series about the coercive form, lifting with $v$ itself. Cauchy estimates give the stated translation bounds. For the normal derivatives the equation has form
$$
 \partial_\sigma^2 v=
    \sum_{l\le1,\ l+|\beta|\le2} a_{\beta l}(Y)
                             \partial_Y^\beta\partial_\sigma^l v
$$
with uniform analytic coefficients on a fixed smaller complex chart. The coefficient of the solved derivative is bounded away from zero there by the linear limit. Consequently
$$
 \|\partial_\sigma^k\partial_Y^\alpha v\|_2
              \le C M D^k E^{|\alpha|}(k+|\alpha|)! .
$$
For the induction on $k\ge2$ differentiate the solved equation $k-2$ times normally and $\alpha$ times tangentially. If $s$ derivatives hit a coefficient, their cost is at most $C_0^{s+1}s!$ and the binomial sum is $\binom{|\alpha|}{s}$. The factor $s!\binom{|\alpha|}{s}(k+|\alpha|-s)!$ is at most $(k+|\alpha|)!$. Take $E>2C_0$ also large enough for the tangential estimates, then $D$ large compared with $E^2$ to absorb the geometric sum and finitely many terms. Sobolev embedding on the half-ball using two more derivatives yields supremum factorial bounds up to the flat face. Taylor expansion gives a fixed real analytic continuation with norm $C M$ on a smaller ball crossing that face. Returning by $X=\sigma+F_{m,t}(Y)$ gives a scaled Helmholtz solution across the polynomial graph on another fixed neighborhood, with the same type of bound. All radii are independent of $m$ once $t$ is sufficiently small for it.

Apply this to $\widehat v_n$ and compare its returned field to $V^{(m)}$ in scaled coordinates. On a fixed interior ball within the collar (R6)–(R7) give error at most $C_m t^{-p_2+\theta_2 m}$ with $\theta_2>0,p_2$ fixed. Indeed the change in the value of the smooth comparison field under the two chart maps costs $O_m(t^m)$ there. Propagating the difference of the two Helmholtz fields on the fixed collar gives error at the polynomial wall point $(F_{m,t}(Y_0),Y_0)$ at most $C_m t^{-p_3+\theta_3m}$ with $\theta_3>0,p_3$ fixed. The returned field vanishes there. The difference between evaluating the comparison at this wall and at the true one is $O_m(t^m)$. Choose a fixed $m$ large enough that both exponents exceed $j$ and then take the sequence limit. This contradicts (R5), proving (R2).

## 4. Using a genuine closure

If both $b_g,b_h$ are flat at a circle point, consider $w=(u-u\circ M)/2$ on $H$. Its value on the positive graph is $-b_g$ and its $x$ derivative is $b_h$. Vanishing of both complete tangential jets implies vanishing of its full jet by the elliptic equation in a graph chart, since the graph is noncharacteristic and $\partial_x$ is transverse. Thus $h=w_x|_I$ is flat there. This proves the stated joint finite-jet implication. At a rim point $b_h=h$ in values.

For the analytic graph in §1, $u$ is analytic up to and through this part of its own wall by local analytic Dirichlet regularity, also proved by the half-ball argument just given on small rescaled charts. The second evaluation in $b_h$ is internal in the disk and uses the actual analytic collar at the rim. Hence $b_h$ is analytic on a neighborhood of the entire closed disk. If it is flat at every circle point it vanishes on that whole disk. Put
$$
           v=\tfrac12\{u_x+u_x\circ M\}\quad\text{in }H .
$$
Then $v=0$ on the positive graph, $v=h$ and $\partial_x v=0$ on the aperture. Test Green's identity for $u,\bar v$ on $Q_+$. Both values vanish on the true graph, and the outward normal at the disk is $-e_x$. What remains is $\int_I |h|^2=0$. The fields are smooth to these faces, and the edge has no surface measure. This argument also works for one fixed real projection of both fields. Thus a true nonzero $h$ has a finite-order mismatch and (R2) holds on this derivative datum alone.

Finally for an actual match $D=\mathcal Hh$. The minimizing load for agreement on degrees through $n$ is exactly the orthogonal projection of $h$ onto $\mathcal V_n$, since the kernel of the finite map is its orthogonal complement. Hence
$$
                       A_\infty^2-A_n^2=e_n(h)^2 .
$$
This proves (R3). Both branches are retained. The positive chamber was used through its actual physical graph and Green pairing, not by freely changing the aperture phase. Changing that closure without changing the negative data keeps $A_n$ fixed and still requires this test at the new closure. When the graph is merely smooth and both traces $b_g,b_h$ are flat at the rim, the polynomial argument alone offers no estimate. The joint exponential test (R1) remains in force.
