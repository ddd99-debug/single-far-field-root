# One point of the true inner field and the price of matching to high order

For the original three-dimensional sound-soft CB problem, can the complex FF4 column of one fixed plane wave be invariant under its axial half-turn when the material is not? Work at $k=1$, $p=e^{iz}$ with coefficient one, and $R(x,y,z)=(-x,-y,z)$. Our results here concern the search for this special counterexample to the general statement. They do not decide CB.

The problem in [the physical finite-order construction](spectrum-global.md) is that one can remove successively more noninteger terms without knowing whether this can ever be done on **one fixed legal pair**. We prove an estimate costing an exponential in the order, with no dependence on the sizes of any of the Taylor coefficients, or even on the constants or neighborhoods in the Taylor remainders. It applies to moving physical designs with the indicated uniformity. In particular we do not require smoothness up to an open part of an edge, the hypothesis used in [the earlier Mellin argument](roots-inner.md). The angle can vary along the edge.

## 1. A local theorem

Let two real analytic faces of a three-dimensional Dirichlet domain meet transversely along a real analytic curve through $P$. In a neighborhood of $P$ the fluid has reentrant opening $\alpha(s)\in(\pi,2\pi)$ in the normal plane, with $s$ arclength along the curve and $s(P)=0$. The domain is the exterior of the intersection of the two local material sides. Write $S$ for the extension of the first face across the edge into the fluid. Denote a fixed truncated edge neighborhood in the fluid by $V$. Suppose
\[
     (\Delta+1)U=0,\qquad U\in H^1(V),\qquad
                    U=0\ \text{on the two faces}.
\]
Take a positive integer $N$. Suppose at the **single point** $P$ there is a complex polynomial $J$ of total degree less than $N$ such that
\[
             U(X)=J(X-P)+O(|X-P|^N),\qquad X\in V,\ X\to P.         \tag{118}
\]
This is one-sided. It requires no differentiated remainder bounds. The next result also applies with (118) replaced by (129) below.

There exist a fixed nonempty relatively open patch $S_0\Subset S$ and $c,C>0$, depending only on the local analytic geometry and the available neighborhood, such that
\[
                 \sup_{S_0}|U|\le C e^{-cN}\|U\|_{H^1(V)} .          \tag{119}
\]
No constant depends on $J$ or the implicit constant in (118). Arbitrarily high such orders at that one point force a true open zero patch. The proof uses evolution in the **imaginary part of the logarithm of the radius** in normal coordinates at the edge.

## 2. Fixing three rays

Take an analytic orthonormal normal frame along the local analytic edge $\gamma(s)$. Write the physical point as
\[
 X(s,r,\theta)=\gamma(s)+r\big(e_1(s)\cos\Theta(s,r,\theta)
                                   +e_2(s)\sin\Theta(s,r,\theta)\big).
\]
The two faces have polar angles $\theta_A(s,r),\theta_B(s,r)$ analytic in $s,r$ with $\theta_B(s,0)-\theta_A(s,0)=\alpha(s)$. Indeed substitute the polar point in their analytic equations, divide by $r$ and use the simple angular root of the first-order term. Choose a continuous lift of angles and a consistent orientation. Write $\alpha_0=\alpha(0)$. We use $0<\theta<\alpha_0$ and impose
\[
 \Theta(s,r,0)=\theta_A(s,r),\qquad
 \Theta(s,r,\pi)=\pi+\theta_A(s,-r),\qquad
 \Theta(s,r,\alpha_0)=\theta_B(s,r).
\]
Use quadratic interpolation in $\theta$. At $s=r=0$ the result is $\theta_A(0,0)+\theta$, so this gives an increasing chart at all sufficiently small real $|s|,r$. Its middle ray is the actual continuation $S$. In particular the trace on $S$ will be evaluated at a **constant real angle**, even in the continuation argument.

Set $\lambda=\log r$, $E=\partial_\lambda$, $D=\partial_\theta$, and write $u$ for $U$ in this chart. After multiplication by $r^2$ and division by the coefficient of $D^2$, the equation takes the form
\[
       E^2 u+D^2 u=\mathcal B u .                                  \tag{120}
\]
All coefficients on the right are real analytic in $s,r,\theta$ and bounded on smaller complex neighborhoods with $\theta$ on the closed interval. There is no $D^2$ term on the right. For terms with no $\partial_s$ derivative the coefficients vanish to order at least one in $(s,r)$, meaning a bound by $C(|s|+|r|)$. For terms with one or two $\partial_s$ derivatives they are $O(|r|^2)$.

Here is a verification. In the regular tube variables $(s,X_1,X_2)$ in the normal frame the transverse inverse metric is $I+O(|X_\perp|^2)$, the mixed entries are $O(|X_\perp|)$, and all coefficients including first-order coefficients are bounded analytic. At fixed $s$, the leading transverse Laplacian after multiplying by $r^2$ in the original angle is $E_{\rm old}^2+\partial_{\rm old\ angle}^2$. The replacements are $E_{\rm old}=E-r\Theta_r D/\Theta_\theta$ and $\partial_{\rm old\ angle}=D/\Theta_\theta$. At fixed normal coordinates the longitudinal derivative becomes $\partial_s-\Theta_s D/\Theta_\theta$. Each original transverse derivative costs at most one $r^{-1}$ times a bounded analytic combination of $E,D$. The stated orders follow, including after differentiating the coefficients in these substitutions. The pullback also retains the elliptic divergence form for real variables with volume density comparable to $r^2\,ds\,d\lambda\,d\theta$ and gradient equivalent to the triple $(r^{-1}E,r^{-1}D,\partial_s)$.

## 3. Analytic bounds in the real logarithm and the edge parameter

Put $M=\|U\|_{H^1(V)}$. On smaller real product coordinates, with $\lambda$ extending to $-\infty$, we have
\[
 \sup_{s,\lambda}
     \|\partial_s^j E^l u(s,\lambda,\cdot)\|_{H^1(0,\alpha_0)}
         \le C M B^{j+l}(j+l)!\qquad (j,l\ge0).                   \tag{121}
\]
We include the weak regularity argument. Only a zero trace on the two sides and finite energy at the edge are used.

Use the measure $ds\,d\lambda\,d\theta$ and the energy norm $\mathcal H$ consisting of the $L^2$ norms of $E u,D u,r\partial_s u,r u$. On functions with zero side trace this controls the unweighted $L^2$ norm by the angular Dirichlet inequality. In the real weak equation the normalized derivative vector is $(E,D,r\partial_s)$ and the matrix is bounded, uniformly elliptic and analytic in $s,r$ to $r=0$ on the closed angular interval. This follows by the same coordinate substitutions as in §2, now in the gradient pairing, using the volume factor $r^2$ times an analytic factor. Tests vanishing at the sides and compactly supported away from the outer and longitudinal ends may be used up to $r=0$. One may cut off at $\lambda\to-\infty$ and pass to the limit by finite energy and the unweighted $L^2$ bound.

For $\beta=(j,l)$ let $v_\beta=\partial_s^j E^l u$. The weak equations for these functions are obtained by shifting $(s,\lambda)$ to $(s+\sigma,\lambda+\eta)$, pulling back, and differentiating in $(\sigma,\eta)$ at zero. The factors $e^\eta$ in the normalized vector and density are absorbed in the matrix and potential. Parameter derivatives of order $a$ of these coefficients are uniformly bounded by $C^{a+1}a!$. For two nested smaller product regions $\mathcal D_{\tau'}\subset\mathcal D_\tau$, with upper radius and longitudinal endpoints varying linearly in $\tau$ in fixed compact subintervals of the available chart, $0\le\tau'<\tau\le1$, the energy test gives
\[
 \|v_\beta\|_{\mathcal H(\mathcal D_{\tau'})}
 \le \frac{C}{\tau-\tau'}\|r v_\beta\|_{L^2(\mathcal D_\tau)}
     +\sum_{0<\mu\le\beta}\binom\beta\mu C^{|\mu|+1}|\mu|!\,
            \|v_{\beta-\mu}\|_{\mathcal H(\mathcal D_\tau)}.         \tag{122}
\]
Indeed use a cutoff squared times $\overline v_\beta$, with normalized derivatives of the cutoff bounded by $Cr/(\tau-\tau')$. The differentiated matrix terms are paired with the gradient of this test and lower-order terms with the test itself. Cauchy–Schwarz and absorption give (122). At positive order the first term uses at most $C\|v_{\beta-e}\|_{\mathcal H}/(\tau-\tau')$ for either index $e$ that lowers a positive component.

For justification, at each new derivative replace the last parameter differentiation of the preceding weak equation by a difference quotient. On slightly smaller domains the quotient is bounded in $r L^2$ in the sense of $\|r\,\cdot\|_2$, by integration of the respective $s$ or $\lambda$ derivative controlled by the preceding energy. The matrix difference terms are bounded in the dual energy pairing by previously controlled energies: differences of lower $v$ terms use one more shift derivative at most up to the preceding order. Translations in $\lambda$ change the weights by bounded factors. The same energy estimate therefore gives a uniform local $\mathcal H$ bound for the quotient. Weak compactness identifies the differentiated function, retains its zero side trace and gives the differentiated equation. This proves the estimate in its exact differentiated form, with the binomial factors displayed, without assuming initial smoothness at the edge.

For target order $n>0$ shrink $\tau$ by $1/n$ at each order. Induction bounds the energies at order $m\le n$ by $CM(B_1 n)^m$: the sum of $\binom\beta\mu a!$ over $|\mu|=a$ is at most $m^a$ and we choose $B_1$ so the resulting geometric sum and the first term factor total less than one. Since $n^n\le e^n n!$, this gives factorial estimates. Use the angular inequality and one-dimensional Sobolev embedding successively in $s,\lambda$ with values in $H^1$ of the angular interval. The extra mixed derivatives through one in each variable are included by increasing $B$. Unit intervals in $\lambda$ give uniform constants down to $-\infty$. This proves (121).

In particular at any real small $r_0=e^{\lambda_0}$ and $s=0$, $u$ has a holomorphic germ in $\lambda-\lambda_0,s$ of fixed bidisk radius with values in $H^1_0(0,\alpha_0)$ and norm $\le CM$. This follows by Taylor's theorem from (121), including for one additional derivative with a smaller radius. Equation (120) supplies $D^2u$ locally in $L^2$ of the angle on these bidisks in the same way.

## 4. Long imaginary displacements

We show that on the middle ray the holomorphic germ continues with bound $CM$ to
\[
        \Re\lambda<-L_0,\qquad
        |\Im\lambda|<c_1 e^{-\Re\lambda/4},\qquad
        |s|<c_1 e^{\Re\lambda/2}.                                  \tag{123}
\]
The variable $\lambda$ is not taken modulo $2\pi i$. The neighborhood in $s$ shrinks.

Fix a real center $\lambda_0$ and put $\epsilon=r_0^{1/4}$, $s=r_0^{1/2}y$, $\lambda=\lambda_0+a+it$. First use real $t$ near zero and $a,y$ complex in a bidisk of fixed small radius $R$ from (121). Define in the Hilbert space $\mathscr H=L^2(0,\alpha_0)^4$
\[
       W=(E u,\ D u,\ \epsilon\partial_y u,\ \epsilon u).
\]
Then
\[
       \partial_t W=\mathcal A W+\mathcal P(t) W,\qquad
       \mathcal A W=(-iD W_2,iD W_1,0,0).                           \tag{124}
\]
The perturbation $\mathcal P$ involves multiplication and at most one derivative in $a$ or $y$, **no derivative in $\theta$**. Its matrix multipliers on the angular interval are bounded by $C\epsilon$, uniformly for all real $t$ and $a,y$ in that fixed bidisk. To verify this, use $\partial_t=iE$ and the right side of (120) in the first component. Any derivative of $D u$ there is an $a$ or $y$ derivative of $W_2$, since $D^2$ is excluded. The $E^2$ term on the right is written $\partial_a W_1$. Coefficients without longitudinal derivatives are $O(\epsilon^2)$ and even a term in $u$ costs only $1/\epsilon$. Longitudinal differentiation in (120) costs $r_0^{-1/2}$ once per derivative against $O(r_0^2)$, with at most one further factor $1/\epsilon$ to use $W_3$. The third and fourth components of the perturbation are $i\epsilon\partial_y W_1,i\epsilon W_1$. The coefficient bounds follow for every real $t$ because $|e^{\lambda_0+a+it}|=r_0 e^{\Re a}$. The coefficients are holomorphic in the two disk variables.

The group $G(t)$ generated by $\mathcal A$ is unitary. Use the normalized sine basis in the first component and cosine basis in the second, with the constant in the second left fixed. The pair of order $j\ge1$ has matrix with two off-diagonal entries $i j\pi/\alpha_0$ and zero diagonal. The two other components are fixed. Integration by parts gives exactly (124) on the initial germ, since $W_1$ has zero endpoint traces and $W_2$ has one $L^2$ angular derivative. Thus this germ solves the integral equation
\[
        W(t)=G(t) W(0)+\int_0^t G(t-u)\mathcal P(u) W(u)\,du .        \tag{125}
\]
Its solution continues on smaller fixed bidisks up to $|t|\le c_2/\epsilon$ with $\mathscr H$ norm at most $CM$.

Here are details of the continuation, including why the new time variable still represents a holomorphic displacement. For functions with values in $\mathscr H$ bounded and holomorphic on a bidisk, write $|\cdot|_b$ for the supremum norm at radius $b$. Cauchy's formula gives
\[
           |\mathcal P(t)W|_{b'}\le
                   \frac{C\epsilon}{b-b'}|W|_b,\qquad 0<b'<b\le R.
\]
Iterate the integral starting at $G(t)W(0)$. For the term with $m\ge1$ integrations, subdivide the loss of radius $R-b$ equally among the $m$ factors. Its norm on radius $b$ is bounded by
\[
            CM\,\frac{|t|^m}{m!}
                        \left(\frac{C\epsilon m}{R-b}\right)^m .     \tag{126}
\]
The ordered simplex contributes the factorial and the group costs one. These Hilbert integrals can be taken pointwise, with local continuity and holomorphy by the uniform bounds. Since $m^m/m!\le e^m$, the series converges uniformly for $b\le 3R/4$ and $|t|\le c_2/\epsilon$ for small fixed $c_2$. It solves (125) on smaller disks by termwise differentiation in $a,y$ and integration. The same iteration on a difference with zero initial value proves uniqueness on a smaller bidisk for bounded solutions on a larger one, using (126) with their norm in place of the initial bound and a fixed positive radius loss. We take $c_2$ small enough for losses of $R/8$ and time intervals up to $2c_2/\epsilon$. This proves agreement with the initial germ at small real times for positive and negative displacements.

For small real $h$, $W(t+h,a,y)$ and $W(t,a+ih,y)$ solve the same integral evolution starting at $t=0$ with the same initial value on smaller disks. In fact the coefficient dependence on $t,a$ is through $a+it$, time translation of (125) uses the group law, and the initial agreement is the one just proved. Uniqueness with another fixed radius loss yields
\[
                    W(t+h,a,y)=W(t,a+ih,y)
\]
on, say, radius $R/4$ for times in the common range. Reducing $c_2$ if necessary keeps a uniform margin. This proves that the resulting continuation is holomorphic in $\lambda$ and $s$, not just a bounded evolution for real time. The relation $D W_4=\epsilon W_2$ and the zero endpoint traces for $W_4$ persist: pairing against smooth angular tests the integration-by-parts identity including endpoints extends holomorphically from the germ. Hence $u=W_4/\epsilon$ is in $H^1_0$ of the angle and its supremum is bounded by $C\|W_2\|_2\le CM$ by the one-dimensional inequality. This avoids a loss $1/\epsilon$ in evaluation. Evaluation at $\pi$ is holomorphic, for instance by integration of $W_2$ from zero.

The continuations of $u$ and $D u$ on rectangles about neighboring real centers agree on overlaps by uniqueness of holomorphic extension, since they agree near the real axis. They may be chosen with real half-width independent of the center and imaginary half-height proportional to $e^{-\lambda_0/4}$, and with $s$ disks about zero. Their overlaps are connected. The scaled components of $W$ are converted back before this identification. This proves (123).

## 5. A half-plane and loss independent of the Taylor constants

Fix real $|\zeta|\le1$. In (123) take $s=\zeta e^\lambda$ and the middle angle $\pi$. On the right half-plane $\Re w>0$ put
\[
        \lambda=-L_1-w-8\log(1+w),\qquad
        f_\zeta(w)=u(\zeta e^\lambda,\lambda,\pi).                 \tag{127}
\]
Here $u$ is written in the order $(s,\lambda,\theta)$. With $L_1$ sufficiently large these arguments lie in (123). Indeed $|\Im\lambda|\le|\Im w|+4\pi$, while $e^{-\Re\lambda/4}=e^{(L_1+\Re w)/4}|1+w|^2$. The $s$ bound follows by increasing $L_1$. Thus $|f_\zeta|\le CM$.

Suppose first (118). The analytic map
\[
          (s,r)\longmapsto
       \gamma(s)+r\big(e_1(s)\cos\theta_A(s,r)
                       +e_2(s)\sin\theta_A(s,r)\big)
\]
gives the first actual face on $r>0$ and $X(s,-r,\pi)$ on $r<0$. The polynomial $J$ composed with this map minus the center in its argument has Taylor coefficients zero through order $N-1$ at the origin. Indeed the one-sided estimate and the zero boundary data give an $O((|s|+r)^N)$ bound on an open real half-disk, by taking limits at each smooth face point. No nonzero homogeneous polynomial of lower degree can have that bound. Hence the same order bound on the other half-disk follows by ordinary Taylor expansion of the composition. Reusing (118) in the fluid gives
\[
              |U(X(\zeta r,r,\pi))|=O(r^N),\qquad r\downarrow0.      \tag{128}
\]
We only need the weaker, possibly nonuniform, condition
\[
     \liminf_{r\downarrow0}
       \frac{\log|U(X(\zeta r,r,\pi))|}{\log r}\ \ge N
             \quad\text{for each }|\zeta|\le1.                     \tag{129}
\]
At a zero the ratio is interpreted as $+\infty$.

If $M=0$ we are done. Divide (127) by $CM$ and call the result $f$. It is bounded by one. Along the positive real axis it satisfies $\log|f(t)|\le-Nt/2$ for all sufficiently large $t$, where the starting point may depend on everything. On the half-plane slit along $[H,2H]$ use
\[
              B_H(w)=H^{-1}\int_H^{2H}
                          \log\left|\frac{w+x}{w-x}\right|\,dx .
\]
This positive harmonic function is zero on the imaginary axis, tends to zero at infinity for each fixed $H$ and is bounded on the slit by a numerical constant by scaling and logarithmic integrability. On $1\le w\le2$ it is bounded below by $c/H$ for $H>4$. For example use $\log((1+a)/(1-a))\ge2a$ with $a=w/x$. The maximum principle for $\log|f|+c_3 N H B_H$ with a numerical $c_3>0$ small gives
\[
                    |f(w)|\le e^{-c_4 N}\qquad (1\le w\le2).
\]
One can exhaust by bounded half-disks since $\log|f|\le0$ and $B_H$ tends uniformly to zero there at infinity. Take $H$ beyond the starting point separately for each $\zeta$. The conclusion is independent of $H$. On the real interval in (127), $e^\lambda$ sweeps a fixed nontrivial closed interval away from zero and $\zeta$ fills a real strip. Its interior contains a relatively compact open patch of $S$. This proves (119). In particular, even though the transition radius at which a prescribed Taylor remainder is accurate can be arbitrarily small, it does not enter (119).

## 6. Uniformly to the rim

We strengthen (119). On a fixed small interval of the edge coordinate, and **all** small positive transverse radii down to zero, one has
\[
                |U(X(s,r,\pi))|\le CM e^{-cN}.                     \tag{130}
\]
Indeed in §5 use any real $w\ge1$ and $H>2w$ arbitrarily large. Now $B_H(w)\ge c w/H$, so the bound for $f$ is $e^{-c_4 N w}$. As $-\lambda=L_1+w+8\log(1+w)\le C w$ on this real ray, this gives
\[
     |U(X(s,r,\pi))|\le CM r^{c_5 N}
                      \quad(0<r<r_1,\ |s|\le r)                    \tag{131}
\]
with uniform $r_1>0$. At each such real $r$, (121) gives a **fixed** holomorphic disk $|s|<b$ with bound $C M$ for this trace, independently of $r$. This last fixed disk concerns only real $\lambda$ and does not require a fixed $s$ width for the entire continuation (123).

For $r<b/8$ use in this disk the slit $[-r,r]$. Its harmonic measure is at least $c/\log(1/r)$ on $|s|\le b/2$ for all sufficiently small $r$. Indeed normalize the Green potential
\[
      \frac1{2r}\int_{-r}^r \log\left|\frac{b^2-s x}{b(s-x)}\right|dx
\]
by a sufficiently large constant times $\log(1/r)$. It vanishes on $|s|=b$, is bounded by one after normalization on the slit by scaling, and its unnormalized value on $|s|\le b/2$ is bounded below by a positive constant. Apply the maximum principle with (131) as in §5. This proves (130).

Suppose the edge extends to a compact connected analytic circle with the two sides analytic in a neighborhood of the circle. The result propagates along the **whole** circle with a fixed change of constants, taking $M$ on the whole fixed collar. In each chart we use $r$ equal to Euclidean distance to the edge in a sufficiently small tubular neighborhood. The foot point and this radius agree on overlaps and the continued surface is labeled consistently. At fixed small $r$ its trace is bounded on uniform local complex arclength disks by (121). A finite chain of overlapping arclength intervals gives (130) everywhere. For example propagate from a real interval of fixed positive relative length to a larger compact subinterval in a disk by the preceding Green potential estimate with a fixed slit. A finite covering and compactness suffice. No uniform lower bound on $r$ is used.

## 7. Application to true crossing designs

Let $B=RA$, $C=A\cap B$. Consider the two graph geometries in [core.md](core.md) or any pair with the following properties. The common exterior is connected, $G_C=G_A\cup G_B$ is connected, the inner boundary of the Lipschitz $C$ consists of the inner wall faces up to the meeting curves, and $S=\partial A\cap G_B$ is connected and real analytic. The candidates are distinct and have the original smooth complete walls. At a point $P$ on an exposed transverse edge assume both original walls analytic locally. No condition on the angle apart from transversality is needed. Use the true total $U_C$ with coefficient-one incident plane, never a field obtained by specifying freely chosen incoming modes.

If (118) or (129) holds for unbounded $N$ at $P$ on this pair, then the full far fields of the two original smooth bodies agree. Indeed (119) yields a real open zero patch in $S$ and analyticity in the open connected face gives zero on all of $S$. The physical core already has zero trace on $\partial A\cap B$. Together these are the complete zero condition for the restriction to $G_A$, since the edge has surface measure zero. Exterior uniqueness identifies the restriction with $U_A$. The symmetry of $C$ and of the prescribed plane identifies the other restriction with $U_B$ and gives identical scattered fields near infinity. Conversely if the far fields agree, the two true totals glue to the core field by Rellich, continuation and exterior uniqueness, as in §1 of [inner-gap.md](inner-gap.md). The one-sided jets at $P$ agree to every order from the open common exterior, and Taylor expansion of each smooth solution up to its own complete wall gives (118) on the union for every $N$. This last implication already holds with smooth local walls. In applying the sufficient direction to several disconnected open faces one needs open zero patches on all components or a symmetry that supplies them.

For a quantitative conclusion take the single-seam radial case with a uniform analytic collar on the entire seam. In particular one can fix both sides on that collar. Fix the entire smooth outer face $S$ and its labeling. The rest of the inner face may vary smoothly, retaining radial positivity on each design, containment in a fixed ball and the uniform clearance $\operatorname{dist}(X,\bar C)\ge c\,\operatorname{dist}_{\bar S}(X,\partial S)$ used in [uniform-gap.md](uniform-gap.md). No uniform derivatives are needed on the variable inner parts. Then either of the order-$N$ tests at one point implies
\[
      \|F_C-F_A\|_\infty+\|F_C-F_B\|_\infty
                       \le C e^{-cN}.                               \tag{132}
\]
Indeed the star-shaped estimate in §1 of uniform-gap.md gives a uniform $M$. Use (130) on the whole collar. On the remaining compact portion of $S$, finitely many fixed analytic charts with uniform fluid clearance give exponential smallness by the same analytic propagation as §3 there. The physical dual Green formula in that section, or the Cauchy–Schwarz bound by the uniform $L^2$ norm of the dual pressure on $S$, gives (132). This uses all angles of the column and no extra information on the experiment. The constants can also be taken uniform with moving $P$ by a finite covering, provided the collar bounds and opening margins are fixed. For several analytic circles the same estimate holds if a test point is supplied for each. The local estimate (119) by itself does not require such coverage.

In a fixed compact smooth family with these uniform data, a sequence of such orders tending to infinity and a fixed positive lower bound on symmetric difference would give an exact counterexample. Here compactness is in the class of admissible smooth pairs, with continuous wall graphs and convergent subsequences in smooth topology. The physical exterior solution is continuous there: on a fixed truncated exterior pull back via extensions of the normal graphs equal to the identity near an enclosing sphere, with the exact outgoing exterior Dirichlet-to-Neumann map at that sphere. The uniformly elliptic coefficients and variational operators converge in norm $H^1\to(H^1)^*$ on the fixed zero-wall test space. The limiting operator is invertible by the usual truncated exterior Fredholm problem and uniqueness. Equivalently add a positive mass for coercivity, using the nonpositive real part of the outgoing spherical Dirichlet-to-Neumann map, and remove it by compact embedding. That spherical sign follows, for example, from the finite positive inverse-power polynomial for the squared modulus of the spherical Hankel function, or one can use the standard Gårding inequality for the exterior map. The inverse is stable under small operator perturbations and the outer representation gives uniform convergence of the far fields. Thus (132) passes to the limit and the positive volume gap passes by smooth convergence. No such fixed family realizing unbounded orders has been found.

