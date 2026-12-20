# What a single plane must pay at a real oblique pole

HM author proof. We use a genuine orthogonal outer rim, including the full graph returning through the hidden disk. We identify the exact single-plane condition (O4) using a family of singular test fields. Their observations are all at the **one specified incident endpoint**. They are mathematical tests of the same physical experiment. They introduce no sources into the physical scattering problem.

The test also gives an inequality for the *coupled* pressure and return errors, without any bound on the size of the chamber input. Its differential imposes arbitrarily many independent real constraints on any open hidden-wall patch, even where the two rim jets and all outer data are fixed. These conclusions are necessary for a counterexample. They neither prove a counterexample nor exclude every isolated solution.

## 1. Geometry and the mixed total

Use $X=(x,u)$ with $u=(y,z)$, a bounded smooth disk $D\subset\mathbb R^2$, and a smooth graph $f$ on $\bar D$ with
$$
            f|_{\partial D}=0,\qquad \partial_{n_D}f=1
                       \quad\text{on }\partial D ,
$$
where $n_D$ points out of the disk. Define $L_f$ by $x<f(u)$ in the footprint and $x<0$ outside it, using height zero on the rim itself. Its lower fluid extends through positive parts of the graph, in particular the return chamber in the example. Work at fixed $k>0$ with $p=e^{ikd\cdot X}$, $d=(0,d')$, $|d'|=1$. Let $U=p+v$ solve the actual mixed problem on $L_f$, Dirichlet zero on the graph, Neumann zero on the exterior plane, $v$ outgoing. Use the FF4 amplitude of the even extension for fields near infinity.

For this mixed problem the standard direct argument on a large truncated half-ball uses the **even** sphere DtN at the end. In detail, the form on $H^1$ with graph trace zero has the volume term $\int(\nabla U\cdot\nabla\bar w-k^2U\bar w)$ and the negative outgoing DtN term, with half the full-sphere pairing of the even extensions. The even extension of traces at the free end is bounded, by reflection of volume functions near the sphere. The order-$l$ DtN multiplier is $k h_l^{(1)\prime}(kR)/h_l^{(1)}(kR)$, with strictly positive imaginary part by the Wronskian and asymptotic $-(l+1)/R+O(1)$ at fixed $kR$, as in oblique.md §2. Volume mass and bounded-order-zero boundary terms are compact perturbations by trace compactness. The form is therefore Fredholm of index zero. Imaginary flux and continuation give uniqueness. The load is $\partial_r p-\mathrm{DtN}\,p$ on the hemisphere. This argument also gives a bounded outgoing inverse for bounded antilinear functionals on the energy space, in particular compactly supported interior or weak boundary loads. In ordinary unconjugated Green identities below the pairings are bilinear.

For orientation, condition (O4) from oblique.md says that a member $V$ of the homogeneous outgoing kernel
$$
  V=0\text{ on the exterior plane},\qquad
  P V=(1+|\nabla f|^2)V_x|_f
       -2\nabla f\cdot\nabla(V|_f)-(\Delta f)V|_f=0
        \quad\text{on the graph}
$$
in the energy space has outgoing vertical primitive $W$ with $-W|_f=p$. The primitive is the one in oblique.md §3, without any extra incident term. Equivalently
$$
                        U_x\in H^1_{\rm loc}(\overline{L_f}).        \tag{E1}
$$
Indeed such a primitive gives the mixed solution $U=p+W$ by uniqueness. Conversely $U_x$ is outgoing because the incident wave is independent of $x$. It vanishes on the exterior plane, and the chain rule $(\Delta_u+k^2)(U|_f)=-P(U_x)$ gives the graph equation off the rim. With the energy condition these two boundary relations imply the full weak form (O3). To justify extension of tests across the rim, first take bounded $H^1$ tests with the required zero plane trace. Cut them off between tube radii $\epsilon^2,\epsilon$ with a logarithmic transition. The cost in squared gradient for the cutoff alone is $O(1/|\log\epsilon|)$, so the tests converge in $H^1$. General tests follow by truncation. The graph form is continuous in these tests by the full-plane $H^{1/2}$ trace bound. The primitive is $U-p$ since any two with the same derivative and decay on every negative vertical ray coincide. $U_x$ cannot be identically zero, since $U$ would equal $p$ along such rays to the graph. For a genuine mirror match the mixed total is the restriction of the smooth own total, hence (E1) is mandatory.

## 2. Isolating the leading channel on a curved closed edge

Let $\ell$ be arclength on the rim, periodic of period $L_0$, and let $s$ be the signed distance in the mirror plane, positive outward. Extend $f$ smoothly across the rim in a fixed collar. Use coordinates
$$
           S=f(\ell,s),\qquad S=r\cos\theta,\qquad x=-r\sin\theta .
$$
Here $r$ is the transverse distance in these new coordinates. It is comparable to physical distance from the rim. Since $f(\ell,0)=0$ and $f_s(\ell,0)=1$, $(\ell,S,x)$ are smooth nonsingular coordinates on a full neighborhood. The metric and volume density are the identity and one up to $O(r)$ in this orthonormal ordering. The $x$ coordinate remains orthogonal to the other two and undistorted. The sector occupied by $L_f$ is exactly $0<\theta<\alpha=3\pi/4$, with true Neumann condition at $0$ and Dirichlet at $\alpha$. The angular modes for the flat operator are
$$
 \phi_n(\theta)=\sqrt{2/\alpha}\cos(\lambda_n\theta),\qquad
 \lambda_n=(2n+1)2/3,\qquad \lambda=\lambda_0=2/3,\quad\phi=\phi_0 .
$$
The same calculation below applies on the two **subsectors** bounded by the additional zero face $\theta=\pi/4$. They use Neumann–Dirichlet on $(0,\pi/4)$ and Dirichlet–Dirichlet on $(\pi/4,3\pi/4)$. In both the first exponent is two. In particular none of the three sectors has exponent one.

### The expansion with estimates

Let $Y$ be any solution of the homogeneous Helmholtz equation with these local homogeneous boundary conditions and finite $H^1$ norm up to the edge. Assume the natural weak Neumann condition where appropriate. In a smaller tube, in the full sector,
$$
          Y=a(\ell)r^\lambda\phi(\theta)+r\,v(\ell,\log r,\theta).
                                                                       \tag{E2}
$$
In the subsectors the first term is absent. The function $a$ is smooth. For every fixed number of $\ell$ derivatives, $v$ and those derivatives belong to $L^2(d\ell;H^2(dt\,d\theta))$ for $t=\log r$ below a fixed cutoff. This notation denotes the ordinary $H^2$ space on the strip in $(t,\theta)$, without exponential weights. The norms and the corresponding $H^j(d\ell)$ norms of $a$ are bounded by a constant times $\|Y\|_{L^2}$ in the original tube. In particular the remainder is $H^2$ up to the corner. We give details to avoid assuming a formal wedge expansion converges.

First the energy estimate on a smaller tube follows from the equation tested with a squared radial cutoff times $Y$, using the homogeneous boundary conditions. All tangential derivatives $\partial_\ell^jY$ are locally $H^1$ up to the edge with the same type of bound. In the weak form in $(\ell,S,x)$ the faces are independent of $\ell$ and coefficients are smooth and uniformly elliptic. Use tangential difference quotients, tested by the squared cutoff times the quotient. Derivatives of the coefficients multiply only the previous first derivatives and the functions themselves in the weak form, bounded by the previous energy norm times the test norm. The undifferentiated $L^2$ norm of the quotient is bounded by the previous first derivative. Absorbing small fractions of the gradient norm proves the estimate for the next derivative. Iterate on shrinking tubes. This argument preserves both the Dirichlet trace and the weak Neumann condition.

On annuli about the edge, the estimate
$$
       \|r\nabla^2_{\ell,S,x}\partial_\ell^jY\|_{L^2}
                      \le C_j\|Y\|_{L^2(\text{original tube})}       \tag{E3}
$$
holds after summing to a smaller radius. To see it, cover each dyadic annulus $r\asymp\rho$ by balls of radius $c\rho$ with doubled balls meeting at most one face. The enlarged annuli have bounded overlap. On a ball, with a flat Dirichlet or Neumann face if present, one has for $y=\partial_\ell^jY$ and $F$ its volume load
$$
 \rho\|\nabla^2 y\|_{L^2(\text{ball})}
 \le C\big(\|\nabla y\|_{L^2(\text{double})}
        +\rho\|y\|_{L^2(\text{double})}
        +\rho\|F\|_{L^2(\text{double})}\big).
$$
Indeed apply tangential differences and cutoff energy testing in the doubled ball. The cutoff derivatives cost $O(1/\rho)$ times the old first derivative norm. A differenced $L^2$ load is tested by moving one difference onto the localized test, costing its gradient norm. The zeroth-order term can be included in the load. The normal second derivative follows by solving the uniformly elliptic equation, and interior balls allow all directions. For the Neumann face the physical condition is exactly $\partial_x y=0$, which is also homogeneous conormal there because the $x$ coordinate is orthogonal. In the equation for $j>0$, the differentiated coefficients times second derivatives of the previous orders are bounded by induction in this same estimate with the weight $\rho$. This proves (E3).

Take $y=\chi(r)Y$ with $\chi=1$ near zero, zero outside a smaller tube. It still has homogeneous face data. In the **flat transverse equation**
$$
                    (\partial_S^2+\partial_x^2)y=F
$$
the right side is $L^2(r\,dr\,d\theta\,d\ell)$ with all $\ell$ derivatives of each fixed order. In fact the pure $\ell$ second derivatives have already been estimated. The other second-order errors in the flattened metric have coefficients $O(r)$ and are bounded by (E3), as are the differentiated errors, since the leading metric at $r=0$ is independent of $\ell$. First derivatives, mass and cutoff terms are bounded as well.

With $t=\log r$, solve on the entire $(t,\theta)$ strip
$$
            ((\partial_t+1)^2+\partial_\theta^2)v=e^t F
$$
with the same angular conditions. The load belongs to unweighted $L^2(dt\,d\theta\,d\ell)$. Fourier transformation in $t$ and the orthonormal angular expansion give the inverse denominators $(1+i\xi)^2-\lambda_n^2$, with modulus bounded below by $c(1+\xi^2+\lambda_n^2)$. Indeed there is no exponent one, and large frequencies are bounded by the real part. The same holds for both subsectors. This yields the asserted strip $H^2$ estimates, including all tangential derivatives by commutation.

The difference $y-e^t v$ in each angular order is $a_n(\ell)e^{\lambda_n t}+b_n(\ell)e^{-\lambda_n t}$. Test first on finite strips, where all changes of variables are regular. Near $-\infty$ the angular energy of $y$ controls its unweighted $dt\,d\theta$ mass by the presence of a Dirichlet endpoint, and $e^t v$ is also square integrable there. Hence $b_n=0$. Near $+\infty$ the cutoff makes $y$ zero, and $v$ is square integrable, so $a_n=0$ whenever $\lambda_n>1$. This gives (E2), with the estimate on $a$ by comparing on a fixed strip of finite length. Cartesian transverse derivatives of order two of $r v$ cost at most $C/r$ times the strip derivatives through order two, which are square integrable after cancellation with the physical volume factor $r^2\,dt$. Mixed and tangential derivatives obey the same or easier bounds. The $r^\lambda\phi$ term has $x$ derivative outside $H^1$ whenever $a\ne0$, since this derivative is a nonzero homogeneous function of order $\lambda-1$ in the transverse variables, with nonintegrable squared gradient near zero. Applied to $Y=U$, this proves that (E1) holds exactly when $a=0$.

One consequence needed below concerns the *subsector* solutions. On a Dirichlet face meeting the edge, their conormals satisfy
$$
      \|\partial_\nu Y\|_{L^2(r^{-1}dS,\ r<r_*)}
                   \le C\|Y\|_{L^2(\text{original tube})}.          \tag{E4}
$$
Here $r_*>0$ is small and fixed. Indeed the trace of each first physical derivative is bounded by the strip traces of $v$ and its first derivatives, with bounded coefficients. The angular endpoint trace inequality in the strip and $r^{-1}dS\asymp dt\,d\ell$ give (E4).

## 3. Dual singular fields and the exact endpoint

For each smooth complex edge density $b(\ell)$ define the local singular part
$$
                 S_b=\chi(r) b(\ell) r^{-\lambda}\phi(\theta).
$$
It belongs to $L^2$ but not $H^1$ if $b$ is nonzero. It has homogeneous face conditions away from the edge. The classical residual $R_b=(\Delta_X+k^2)S_b$ off the edge is $O_b(r^{-\lambda-1})$ by the same metric expansion and cancellation of the flat harmonic term. Thus $rR_b\in L^2$. On the graph-zero test space this defines a bounded volume functional, since $\|w/r\|_2\le C\|\nabla w\|_2$ locally near the edge by angular Poincaré. Solve the outgoing mixed problem for $Y_b$ with load $-R_b$ and homogeneous boundary values, as in §1. Then
$$
                    Z_b=S_b+Y_b                                   \tag{E5}
$$
solves homogeneous Helmholtz with the mixed data off the rim and has the specified singular part modulo local $H^1$. A change of cutoff does not affect $Z_b$, by uniqueness of the finite-energy correction. For this uniqueness one may apply the rim cutoff argument of §1 to the difference. Neither $S_b$ nor $Z_b$ is used as a physical field.

Write $F_{Z_b}$ for the FF4 amplitude of its even continuation at the end. Then
$$
                   F_{Z_b}(-d)=4\lambda\int_{\partial D}a b\,d\ell,
 \qquad
           (\mathrm{O4})\quad\Longleftrightarrow\quad
                     F_{Z_b}(-d)=0\quad\text{for every }b .          \tag{E6}
$$
In this formula $a$ is from the actual mixed solution in (E2). There is no conjugation of $b$. In particular a general Herglotz superposition of tangential waves would instead give its superposition of endpoint tests. Such a cancellation does not certify (E6) at any one endpoint.

To verify (E6), use Green's formula for $U\partial_\nu Z_b-Z_b\partial_\nu U$ on the truncated domain with a small tube removed. At a large hemisphere the term is $-F_{Z_b}(-d)/2$. The two radiating terms cancel by the bilinear exterior Green identity and the incident term uses the full-sphere formula
$$
 F_{Z_b}(-d)=\int_{\partial B_R}
                (Z_b\partial_r p-p\partial_r Z_b)\,dS ,
$$
with halving by evenness. This normalization follows from the outgoing kernel $e^{ik|X-Y|}/(4\pi|X-Y|)$ by taking the far limit of its exterior Green formula. At the inner tube the normal points toward the edge. The two leading powers give $2\lambda\int ab\,d\ell$ because $\int\phi^2=1$. The $O(r)$ deviations of the flux coefficients have zero limit.

For detail, one can average the small-tube fluxes over $\epsilon<r<2\epsilon$ with factor $1/\epsilon$. In these annuli the leading $r^{\pm\lambda}$ terms have volume norms $O(\epsilon^{1\pm\lambda})$ and gradient norms $O(\epsilon^{\pm\lambda})$. The regular part of $U$ has norms $O(\epsilon^2)$ and $O(\epsilon)$ by (E2). The finite-energy correction $Y_b$ has norms $O(\epsilon)$ and $O(1)$ by angular Poincaré. Products with one derivative and the averaging factor therefore vanish except for the leading pairing. All estimates use physical volume comparable to $r\,dr\,d\theta\,d\ell$ and the same bounded metric factors for the flux. These arguments also work for complex solutions by bilinearity. This proves (E6).

## 4. The row on the same two real chambers

Assume now the interface geometry in geometry.md and ports.md, or the same decomposition with a smooth deformed disk $D$ and orthogonal outer rim as above. Near the outer rim the extra reflected face in the negative side is $x=-f(u)$ for $s>0$, exactly $\theta=\pi/4$. The part $L_f\cap\{x>0\}$ is $Q_+$, and $L_f\cap\{x<0\}$ splits along $\Sigma$ into $Q_-$ and $E\cap\{x<0\}$. The remaining internal face is $I$. Assume $\bar I$ stays apart from $\bar\Sigma$. A compact change of the positive closing graph inside $I$ is permitted, with its real new $Q_+$ and $C_+$.

Use the impedance maps (3) of the prompt, retaining the impedance $i$ also if working at other $k>0$. We denote their input in $L^2(I)$ by $a_I$ to distinguish it from the coefficient in (E2). Take the **true** envelope $Z=U_O[p]$, $\beta=\partial_n Z|_\Sigma$ and put
$$
    m=C_-a_I,\quad l=C_+m,\qquad R_I=a_I-l,\qquad
    d_\Sigma=\beta-Ta_I,\qquad D_\Sigma=\|d_\Sigma\|_{L^2(\Sigma)} .
$$
Use $w_-$ with input $a_I$ and $w_+$ with input $-m$. Their Dirichlet and same $+x$ derivative traces on $I$ are
$$
 (g_-,h_-)=\big((m-a_I)/(2i),(m+a_I)/2\big),\qquad
 (g_+,h_+)=\big((m-l)/(2i),(m+l)/2\big).
$$
Both $w_-$ and the restriction of $Z$ to the negative half near the outer edge have the subsector regularity used in (E4). The envelope is even by uniqueness and the tangential incidence. Thus the exact identity is
$$
 \boxed{\quad
 \frac12F_{Z_b}(-d)=
      \int_\Sigma Z_b\, d_\Sigma\,dS
        -\frac1{2i}\int_I R_I\,(\partial_x Z_b+iZ_b)\,du .
 \quad}                                                           \tag{E7}
$$
In particular the left side is independent of $a_I$.

Indeed apply the same bilinear Green formula to the piecewise field equal to $Z,w_-,w_+$ on these three regions, with the test $Z_b$. On $\Sigma$ both piecewise traces are zero. The normal of $Q_-$ is $n$, that of the exterior region is $-n$, giving exactly the first integral. At the opening the term is
$$
 \int_I[(g_--g_+)\partial_x Z_b-Z_b(h_--h_+)]\,du .
$$
The stated traces give the second integral. No term is left at the outer rim by the annular estimates of §3 with only regular remainders on the two smaller wedges. At the hidden rim the test is smooth up to the full graph, since that rim is in the interior of this smooth wall. The impedance problems use weak Green pairing on the complete chamber, so no classical differentiability of $w_\pm$ at $I$'s edge is required. More explicitly, use the test multiplied by a cutoff away from the outer rim in the chamber variational identities. Its boundary values on $\Sigma$ are paired by the local Dirichlet conormal formula away from the opening, after a partition separating these two closed sets. On the remaining true Dirichlet walls the test vanishes. On $I$ only the prescribed $L^2$ conormals and the usual traces are used. The outer-rim cutoff errors tend to zero by the same estimates as the averaged flux. This proves (E7). It imposes no relation of equality in the bounded common fluid between the two actual scattering solutions.

For nonzero $b$ the trace of $Z_b$ has a leading term of order $r^{-2/3}$. Consequently the first pairing in (E7) need not extend to an arbitrary unweighted $L^2$ error. The actual $d_\Sigma$ has the weighted bound (E4) and therefore this integral converges absolutely. The following estimate makes explicit the full-face cost in the ordinary norm.

### No input budget in the coupled lower bound

For each fixed admissible geometry, frequency and density $b$, there is a constant such that for all $a_I$,
$$
 \boxed{\quad
 |F_{Z_b}(-d)|\le C_b
   \left(\|R_I\|_2 + D_\Sigma^{2/3}
              (1+D_\Sigma+\|R_I\|_2)^{1/3}\right).
 \quad}                                                           \tag{E8}
$$
Here and throughout this subsection no constant depends on $\|a_I\|_2$. One also has the estimate directly on the **actual** own total
$$
              \|U_A\|_{L^2(\Sigma)}
                         \le C(D_\Sigma+\|R_I\|_2).                \tag{E9}
$$
These statements do not establish a geometry-independent lower bound.

To prove them define $\mathcal W$ on all of $G_A$ by $Z$ on $E$ and $w_-,w_+$ on $Q_-,Q_+$. Its traces across $I$ need not coincide. Choose a ball containing the housing and some free space. For any smooth load $G$ compactly supported in $G_A$ inside the ball, solve $(\Delta_X+k^2)H=G$ in $G_A$, with outgoing condition and zero own trace. At this fixed smooth geometry
$$
  \|H\|_{H^1(\text{ball}\cap G_A)}+
      \|H\|_{H^2(\text{neighborhood of }\bar I\text{ in }G_A)}
                  \le C\|G\|_2 .
$$
The spherical form argument of §1 applies with the full sphere and Dirichlet on the actual smooth wall, and the second bound follows by local Dirichlet regularity. For instance in smooth flattened charts tangential difference tests with cutoffs give all second derivatives involving a tangential coordinate, and the remaining one follows by solving the equation. Smooth chart extension and the usual trace bound control $H|_\Sigma$ and $H|_I,\partial_xH|_I$ in $L^2$, including up to their edges.

The bilinear Green formula with $\mathcal W-U_A$ gives
$$
 \int_{G_A}(\mathcal W-U_A)G\,dX
  =\int_\Sigma H\, d_\Sigma\,dS-
           \frac1{2i}\int_I R_I(\partial_xH+iH)\,du .             \tag{E10}
$$
Both fields in the bilinear pairing are outgoing at infinity and zero on the own wall. At each interface the terms from the genuine $U_A$ cancel. The weak boundary justifications are those of (E7), now with an ordinary regular test. Consequently
$$
 \|\mathcal W-U_A\|_{L^2(G_A\cap\text{ball})}
                   \le C(D_\Sigma+\|R_I\|_2).
$$
In particular (E4) applied to $w_-$ and $Z$ gives
$$
 \|r^{-1/2}d_\Sigma\|_{L^2(\Sigma\cap\{r<r_*\})}
                     \le C(1+D_\Sigma+\|R_I\|_2).
$$
The constant includes the physical $U_A,Z$ on the fixed ball.

For the singular part $S_b$ in (E5) split the face at $r=\delta$. On $r\ge\delta$ its trace has $L^2$ norm at most $C_b\delta^{-1/6}$. On $r<\delta$ the $L^2$ norm of $r^{1/2} S_b$ is at most $C_b\delta^{1/3}$. The finite-energy part $Y_b$ has bounded $L^2$ trace on the interior face by local extension from the Lipschitz edge domain and the trace estimate. Thus the first term of (E7) has magnitude at most
$$
 C_b\big[\delta^{-1/6}D_\Sigma+
                  \delta^{1/3}(1+D_\Sigma+\|R_I\|_2)\big]
$$
for $0<\delta$ sufficiently small. Choose $\delta$ equal to a small fixed constant times $(D_\Sigma/(1+D_\Sigma+\|R_I\|_2))^2$, or let $\delta\downarrow0$ if $D_\Sigma=0$. On $I$ the test and its derivative have bounded norms, giving (E8).

For (E9) use a smooth density $\varphi$ compactly supported inside the open $\Sigma$, and take $G=\varphi\,dS_\Sigma$ in (E10) by smooth approximation. Its $H^{-1}$ norm in a fixed ambient ball is at most $C\|\varphi\|_{L^2(\Sigma)}$ by the surface trace inequality, uniformly as the support varies, since $\Sigma$ is part of a smooth full wall. For each fixed such density approximate by ordinary mollification in $H^{-1}$, supported in a small neighborhood of its support in $G_A$ at a common positive distance from $\bar I$. The solution bound in $H^1$ holds in terms of the $H^{-1}$ norm by the same variational inverse and zero extension of tests at the own wall. The $H^2$ bound near $\bar I$ still holds by homogeneity there. All traces on the right side therefore converge. Near the support of this density the two traces of $\mathcal W$ on $\Sigma$ are both zero, so the piecewise field is locally $H^1$ across it. The left side tends to $-\int_\Sigma U_A\varphi\,dS$. This proves (E9) by density and duality.

In particular the infimum of $D_\Sigma+\|R_I\|_2$ over **all** inputs is zero if and only if there is exact physical matching in this two-room geometry. Indeed the zero infimum forces $U_A$ to vanish on $\Sigma$ by (E9). On the remaining exposed A face it already vanishes, so exterior uniqueness gives $U_A=Z$ on $E$. Reflection gives equal far fields and restriction to the true rooms gives an exact input by ports.md. Conversely exact inputs have zero error. By itself this infimum criterion has no existence content. In contrast, any one nonzero endpoint in (E8) separates the coupled errors, whether or not the negative-room transfer alone is attainable.

### Separating the two equations

If $Ta_I=\beta$ is attained and $\Gamma_+$ is free to vary subject to the physical hypotheses, (E7) becomes
$$
 \tfrac12F_{Z_b}(-d)=\int_I(g_-\partial_x Z_b-h_-Z_b)\,du .         \tag{E11}
$$
The equality of the right side to the $R_I$ term follows by Green's formula with $w_+$ and $Z_b$. Here $g_-,h_-$ are fixed by the true negative side since $T$ is injective. The two sides of (E11) change together with the real closing wall through $Z_b$. It is therefore incorrect to infer that pressure transfer alone forces all the endpoints to be zero. An exact return eliminates the right side, and (E6) then tests the mixed solution for the actual prescribed plane.

## 5. Independent real rows on any open hidden patch

Let $K\Subset D$ be a closed disk of positive radius. Take **real** height perturbations $h$ supported in its interior, so the graph near the rim is unchanged. For every smooth density $b$, define
$$
                \mathcal E_b(f,k,d)=F_{Z_b}(-d).
$$
Then with $A=1+|\nabla f|^2$ and $\zeta=U_x|_f$,
$$
 \boxed{\quad
       D_f\mathcal E_b[h]
                 =2\int_K h A\,\zeta\,(\partial_x Z_b)|_f\,du .
 \quad}                                                           \tag{E12}
$$
Choose the singular cutoff in (E5) sufficiently close to the rim to avoid $K$. Only the ordinary mixed inverse changes with $h$. After a smooth vertical displacement supported away from the sphere and the edge, the energy forms on the fixed domain have volume coefficients analytic in small $C^2$ displacements, by the inverse and Jacobian formulas. The singular residual functional is unchanged under this shape change. The sphere operator and far evaluation are analytic locally in $k>0$ by the outgoing expansion, or for the evaluation by the Green formula on a free sphere. Thus the finite-energy correction and the responses are differentiable in these parameters with continuous derivatives. On any finite-dimensional affine displacement family they are real analytic. For $k$ variation the weak singular residual of §3 also depends analytically on $k$, through its mass term. There is no singular shape differentiation at the rim.

The Eulerian derivative of $Z_b$ is outgoing, of finite energy, with Dirichlet value $-h\partial_x Z_b$ on the graph and homogeneous exterior-plane Neumann condition. This follows by differentiating on interior compact sets and differentiating the transported zero trace on the smooth active patch. The transport term is supported in a region of ordinary smoothness. Pair with the actual $U$ as in §3. The outer hemisphere gives $-D_f\mathcal E_b[h]/2$ and the graph term is $\int h A \zeta(\partial_x Z_b)|_f\,du$, since $(\partial_\nu U)dS=A\zeta\,du$. The derivatives and $U$ have only finite-energy parts at the rim, so the weak Green pairing has no extra term. This proves (E12).

Take **any** $N$ linearly independent smooth real edge densities $b_1,\dots,b_N$. For any fixed $f,k,d$, the map
$$
       h\longmapsto(D_f\mathcal E_{b_j}[h])_{1\le j\le N}
                 \quad(C^\infty_c(K^\circ;\mathbb R)\to\mathbb C^N)
$$
has real rank at least $N$. Indeed the functions $(\partial_x Z_{b_j})|_f$ are complex linearly independent on every open subpatch. A vanishing combination gives zero Dirichlet and normal data for the combination of fields there. Cauchy uniqueness annihilates that field in the connected domain, which is impossible for a nonzero linear combination of the singular traces modulo $H^1$ in (E5). The real densities are also complex linearly independent. Likewise $\zeta$ cannot vanish on an open subset, since that would annihilate the mixed total and contradict the prescribed incidence at infinity. Thus the products in (E12) are independent over $\mathbb C$ on every nonempty patch. Select $N$ points with invertible complex evaluation matrix and approximate their point masses by real smooth nonnegative bump velocities. The resulting complex derivative matrix $M$ is invertible. In particular the $N$ real equations obtained by applying $\Re(M^{-1}\,\cdot)$ to the endpoint vector have invertible derivative with respect to these $N$ real parameters.

If $J$ symmetry is required, take $J$-invariant $f,D$ and the $J$-invariant plane $e^{ikz}$. Choose independent real $J$-even densities, an open patch off the fixed line and the reflected velocities on the reflected patch. All products in (E12) are even, so the factor two preserves the rank. This assertion only requires that the admissible support contain the paired patches. In the original geometry they can lie entirely inside $\Gamma_h$, retaining $\beta,T$ and $C_-$.

### Consequences for physical matching and near matching

At fixed $k,d$, in a neighborhood of any graph passing the full test (E6), the passing graphs are contained in a smooth submanifold of real codimension $N$, for **each** $N$. Concretely, use the $N$ velocities just selected and a closed linear complement in the supported $C^2$ perturbation space. The ordinary implicit function theorem expresses their coefficients as functions of the complement for the $N$ real projected equations. Restriction to smooth perturbations gives the same necessary rows. No claim of a simultaneous right inverse for the infinite system is made.

A finite-dimensional version also allows the frequency and direction to vary after the shape is chosen. Let $k$ run over any compact positive interval and $d'$ over the unit circle. With $N>2$, one can choose finitely many fixed real smooth patch velocities $h_1,\dots,h_M$ and a small parameter box $\mathcal T\subset\mathbb R^M$ about zero such that
$$
 f_t=f+\sum_{j=1}^M t_j h_j,\qquad
 \left|\left\{t\in\mathcal T:
       \min_{k,d'}\max_{1\le i\le N}|\mathcal E_{b_i}(f_t,k,d)|
                       \le\delta\right\}\right|
                           \le C\delta^{N-2}\quad (0<\delta<1).    \tag{E13}
$$
Vertical bars on the set mean Lebesgue measure in parameter space. Keep the same $N$ independent edge densities. For each $k,d'$ select a block of $N$ velocities and the real projection just described. By continuity, on a neighborhood of these incident parameters the derivative of the projected map in that block differs from the identity by less than $1/4$ in operator norm. Use a finite cover of the incident parameter set and take all these blocks. Shrink the box so each such estimate holds with $1/2$ on its corresponding neighborhood for all displacements in the box, using smaller neighborhoods with compact closures if necessary. Holding all other displacement coefficients and $k,d'$ fixed, the projected map in that block is lower Lipschitz with constant $1/2$ by integration along straight segments. Its inverse image of any ball of radius $C'\delta$ has diameter $O(\delta)$ and measure $O(\delta^N)$ in the block. The endpoints have uniformly bounded derivatives in the two incident parameters. Use a net of mesh $\delta$ in those parameters with $O(\delta^{-2})$ points, each point in one of the good neighborhoods. The condition at some choice implies the condition at a net point with a fixed enlarged constant. Fubini and the union bound prove (E13). For fixed incidence no net is needed, giving exponent $N$. In the $J$-invariant version one can vary only $k$, giving exponent $N-1$.

Consequently, if $K$ is inside the hidden wall in the two-chamber geometry, the physical matches at *any* frequency and mirror-tangent direction in this compact set occur in a parameter set of measure zero. Even if one starts at a surviving real pole, the pressure and return errors cannot be made simultaneously small for most of these nearby physical shapes. Precisely, in (E13) one can replace the condition inside braces by
$$
        \inf_{k,d',a_I} (D_\Sigma+\|R_I\|_2)\le\epsilon
$$
and use the bound $C\epsilon^{2(N-2)/3}$ for $0<\epsilon<1$. This uses (E8) with constants uniform on the compact small box. The outer rim, $I$, $\Sigma$ and the tube estimates are fixed. The true own Dirichlet inverse, the mixed inverse, and the actual local fields have bounded norms there by the coordinate pullback, continuity and uniqueness on the compact parameter set. The Dirichlet regularity estimate near $\bar I$ is uniform by the fixed smooth wall in its neighborhood, and the singular test corrections and their traces there are bounded for the finite set of densities. This proves the uniformity. Taking approximating inputs for the infimum in (E8) is sufficient. Each shape still uses just one plane and its own real chamber, without any spectral assumption. The velocity collection, parameter box and constants may depend on $N$.

## 6. Limits of the result

At fixed geometry the endpoint equalities in (E6) characterize the first edge obstruction detected by the finite-energy derivative. They remove only the $2/3$ exponent in the mixed problem. They do not supply higher regularity to all orders at the rim or the complete reflected zero face $\Sigma$. The unweighted norm estimates (E8)–(E9) do not show that $Ta_I=\beta$ alone is impossible. Equation (E11) records the true aperture term that one would lose by filling the cavity. The independent rows and (E13) concern the physical single plane, but exceptional graphs remain possible. No nonzero lower bound on the endpoints has been established for **every** graph, and no graph with all required equalities has been produced.
