# Beyond the vanishing five-jet test on an orthogonal mirror circle

MT author proof. This is a physical exclusion in a specified class, with an application to the missing mirror rows. It does not prove CB. It treats a whole exposed circle. The test applies to a match inferred by sampling, by a single jet under (10), or by any other method.

R1401 Proposition 177 and HT/author/edge.md §§1–2 already give the order-$m+4$ equation on this edge. Its recovery below only checks conventions. The parabolic variables and the triangular change of series are inspired by HT/author/parabolic.md §§1–2. That note tests analytic infinitesimal perturbations for particular auxiliary germ pairs. Here we use a finite identity for the actual walls at unknown leading order, with no analyticity or small-perturbation hypothesis. The higher comparison is with these stated tests.

## 1. A physical exclusion

Fix the model $K=1$, sole unit incident $e^{iz}$, and $M(x,y,z)=(-x,y,z)$. Consider any legal material and its mirror with a transverse circular seam $x=0,\rho=(y^2+z^2)^{1/2}=b$, exposed along its full length to the common unbounded fluid. Use $\phi$ with $(y,z)=\rho(\sin\phi,\cos\phi)$. Scale the coordinates by $1/b$ in defining
$$
 1+u=\sqrt{(|X|-x)/b},\qquad 1+v=\sqrt{(|X|+x)/b}.
$$
Thus $M$ swaps $u,v$. The local wall of the original material is $u=h(v,\phi)$, fluid $u>h(v,\phi)$, with $h(0,\phi)=h_v(0,\phi)=0$. This is orthogonal incidence of the two walls on one another, irrespective of the illumination. All coefficients below are ordinary power coefficients.

**Theorem.** Take $b=4$. If
$$
 h(v,\phi)=v^4-4v^7+E(\phi)v^8+H v^9+O(v^{10}),
 \qquad E\in C^\infty(S^1;\mathbb R),\qquad H\le -1409/2520,        \tag{C1}
$$
with $H$ constant, then the two complete complex far fields differ. No other wall data are fixed. Through the order-$m+4$ condition, every admissible leading order $m$ and angular coefficient pass the local test. Indeed lower rows through $m+7$ allow arbitrary leading and next free coefficients. At equality in (C1) the order-$m+8$ test still permits a real leading term, but cannot accommodate two independent real phases.

This is one instance of two families of equations below, at arbitrarily late orders. They cover the first nonflat departure from the parabolic coordinate wall in a transverse series along the circle. A recipe for realizing (C1) in the finite radial class (2), including a nonconvergent Taylor series satisfying (10), is in §6.

### Why the real coefficients must exist

Suppose the far fields agree. Rellich and interior continuation give equality in the exterior component. The incident wave is invariant under $M$ and uniqueness gives mirror covariance, so the one-sided jets of the actual original total at the seam are symmetric in $u,v$. Indeed one can take derivatives in the open wedge and pass to the seam using each solution on its own smooth side. The zero wall condition holds as a jet identity. No use is made of any continuation through a wall or into hidden fluid.

Each nonzero real linear combination $f$ of the real and imaginary total is nontrivial since its incident part is a nonzero sinusoid and its scattered part decays. Each such $f$ has finite order at every own-wall point. We recall the argument from HT/author/edge.md §1 to make this dependency explicit. Lift $f$ to the harmonic function $e^{Kq}f$ in one extra coordinate. Use smooth boundary normal coordinates and odd reflection of the lifted function, even reflection of the tangential and normal metric-density blocks. The mixed normal block vanishes. The result is a solution $g$ of $\operatorname{div}(B\nabla g)=0$ with positive Lipschitz symmetric $B$ and $B(0)=I$. The conormal fluxes match. On spheres of radius $r$ let $\nu$ be the radial unit vector, $\mu=\nu\cdot B\nu$, and set
$$
 I=\int_{\partial B_r}\mu g^2,\qquad D=\int_{B_r}\nabla g\cdot B\nabla g .
$$
Both are positive by nontriviality and integration by parts. In the lifted dimension $n$,
$$
 I'=((n-1)/r+O(1))I+2D,\qquad
 D'=((n-2)/r+O(1))D+2\int_{\partial B_r}(\nu\cdot B\nabla g)^2/\mu.
$$
The first identity uses tangential integration by parts with $\mu\nu-B\nu=O(r)$ of bounded tangential derivative. For the second integrate the divergence of $Z(\nabla g\cdot B\nabla g)-2(Z\cdot\nabla g) B\nabla g$, where $Z=BX/\mu$ in the lifted coordinates, $Z\cdot\nu=r$ and $\nabla Z=I_{\rm mat}+O(r)$. All interface terms cancel by continuity of the gradient and coefficients. The conormal Cauchy inequality and $D=\int_{\partial B_r}g\,\nu\cdot B\nabla g$ give $(\log(rD/I))'\ge-C$. Thus the frequency is bounded toward zero, and the first identity gives a power lower bound for $I$ excluding an infinite-order jet.

Set $F=\sqrt{\rho/b}\,f$, $\lambda=(Kb)^2$, and $\mathcal T=\partial_\phi^2+1/4$. The scaled physical equation is
$$
   [\partial_u^2+\partial_v^2+V(u)+V(v)]F=0,\qquad
   V(w)=\lambda(1+w)^2+(1+w)^{-2}\mathcal T.                    \tag{C2}
$$
In fact $x/b=((1+v)^2-(1+u)^2)/2$, $\rho/b=(1+u)(1+v)$, and the common meridian metric factor is $(1+u)^2+(1+v)^2$. Gauging by $\sqrt{\rho/b}$ removes the first cylindrical derivative and produces $1/4$. In particular the angular terms of (C2) must be retained.

Let $m$ be the first transverse degree with coefficient function not identically zero on the circle. There is such an $m$, since otherwise the entire Cartesian jet vanishes everywhere on the seam. The degree-$m$ term is harmonic in $u,v$, symmetric, and zero on the axes. It has the form
$$
      F_m=A(\phi)\Im(v+i u)^m/m,\qquad m=2\bmod4,\quad A\not\equiv0 .  \tag{C3}
$$
There is no claim of pointwise nonvanishing of $A$.

## 2. The precise missing row

Use a triangular map $\mathscr T$ acting on formal series in one transverse variable $w$ with smooth angular coefficients. Let $T_l=\mathscr T w^l$ be the operator-valued series with Cauchy data of $w^l$ at zero and
$$
        T_l''+V T_l=l(l-1)T_{l-2},
$$
the right side taken as zero for $l=0,1$. Recursion is purely formal in each finite order. All coefficients are constant-coefficient angular differential operators. With $V_i=[w^i]V$ and $t_{l,j}=[w^{l+j}]T_l$ one has $t_{l,0}=1,t_{l,1}=0$, and for $j\ge2$
$$
 (l+j)(l+j-1)t_{l,j}
 = l(l-1)t_{l-2,j}-\sum_{i=0}^{j-2}V_i\,t_{l,j-2-i}.              \tag{C4}
$$
These statements follow by ascending $l$ and comparing coefficients, starting with the stated initial data. Write $X_0=V_0=\lambda+\mathcal T$, $Y=V_1=2(\lambda-\mathcal T)$, $Z=V_3=-4\mathcal T$. In formulas below $X_0$ is always an operator. The needed entries are
$$
 t_{l,2}=\begin{cases}-X_0/[2(l+1)]& l\ {\rm even},\\-X_0/[2(l+2)]& l\ {\rm odd},\end{cases}
 \quad t_{l,3}=-Y/[4(l+2)],\quad
 t_{l,5}=\frac{X_0Y-(l+3)Z}{8(l+2)(l+4)}\quad(l\ {\rm odd\ for\ the\ last\ two}).
$$
For example at $j=5$ the inhomogeneous term of (C4) is $-Z+3X_0Y/[4(l+2)]$ for odd $l$. This verifies the last formula by induction starting at $l=1$. The other entries follow by the same recurrence with inhomogeneous terms $-V_0,-V_1$.

Consequently $F=\mathscr T_u\mathscr T_v C$ uniquely for a formal harmonic series $C$ in $u,v$, symmetric because the two maps commute and the product commutes with interchange. Invertibility is triangular, and (C2) intertwines with the transverse Laplacian by construction. This is an identity of finite jets at every order. No convergence in the angular variable is invoked.

For degree $l\ne2\bmod4$ the symmetric harmonic term of $C$ has free trace $B_l v^l$ on $u=0$. Its coefficients at $u^i v^{l-i}$ are $B_l$ times
$$
             \binom li \cos((2i-l)\pi/4)/\cos(l\pi/4).
$$
In particular the coefficient at $i=1$ is $+l B_l$ for $l=1\bmod4$, $-l B_l$ for $l=3\bmod4$, and zero for $4\mid l$.
 At $l=2\bmod4$ only the zero-trace harmonic in (C3) occurs, with a new free coefficient. To impose $F(h(v,\phi),v,\phi)=0$, evaluate the angular differential operators on the coefficients **before** substitution. Only at degrees $2\bmod4$ must the residual vanish independently of the new coefficient. The equations include the whole smooth $\phi$ dependence.

## 3. When the first departure is not at degree $0\bmod4$

If the first nonzero transverse term of $h$ has degree $4j+1$ ($j\ge1$), a match is impossible. Indeed take an open arc there where that coefficient is nonzero and choose the first transverse degree $m$ on this arc. The first forced trace at degree $m+4j$ would be the product of that coefficient and $A$, a contradiction. To see there are no earlier forced terms, all freely added resonant harmonics have zero trace on $u=0$ even after the maps, since they are divisible by $u$ and the maps preserve the two Cauchy coefficients. Substitution of the actual wall adds at least $4j$ to transverse degree in each monomial divisible by $u$.

For the next case let
$$
 h=L v^{4j-2}+R v^{4j-1}+E v^{4j}+H v^{4j+1}+O(v^{4j+2}),\qquad j\ge1 .
$$
Here and below the letters in a wall expansion stand for real smooth functions of $\phi$ unless specified as constants. Put $N=m+4j$, $a=m+1$, $c=N-1$. Define
$$
 \mathcal B A= H A-\frac{R X_0 A}{2a}+\frac{X_0(RA)}{2c}
                  -\frac{L Y A}{4a}+\frac{Y(LA)}{4c}.              \tag{C5}
$$
For $j\ge2$, the necessary condition is $\mathcal B A=0$. In fact only the new traces $B_{N-3}=-LA,\ B_{N-2}=-RA$ feed degree $N$ because there is no first correction in (C4). A second use of the wall displacement costs at least $2(4j-3)>4j$ degrees. The remaining terms come from $h T_{m-1} A$. Earlier free resonant terms begin to contribute at degree at least $m+4+4j-3>N$. This proves (C5) as a necessary condition without choosing those free terms.

With $d=c-a$, $p=a/d$, $D=R-L$, the equation for $j\ge2$ becomes
$$
 D A''-2pD'A'+[(D/4+\lambda(R+L))-pD''-2d p(p+1)H]A=0 .
$$
On a nonvanishing-$D$ circle put $A=|D|^p W$. The coefficient of $W$ in the equation with principal part $W''$ is
$$
 \frac14+\lambda\frac{R+L}{D}
       -p(p+1)\left((D'/D)^2+2d H/D\right).
$$
If this is everywhere negative at $m=2$ and the parentheses are nonnegative, integration against $W$ excludes all admissible orders. No division by a coefficient having zeros is needed in (C5).

At $j=1$ add to $\mathcal B A$ the terms
$$
 (-2LE-3L^2R+2L^4)A+\frac{m+3}{2a}L^2 X_0 A
                   -L X_0(LA)+\frac{m+1}{2c} X_0(L^2 A).             \tag{C6}
$$
Indeed $B_{m+1}=-LA$, $B_{m+2}=-(R+(m+1)L^2)A$, and
$$
 B_{m+3}=-(E+(m+1)LR+(m^2+3m-1)L^3/3)A
                 + L X_0 A/(2a)- X_0(LA)/(2c).
$$
Substitution through the next degree uses the cubic $u$ coefficient $-(m-1)(m-2)A/6$ in (C3), taken zero at $m=2$. The $B_{m+1}$ terms at that degree are
$$
 \left[-(m+1)E-m(m+1)LR+(m+1)m(m-1)L^3/6\right] B_{m+1}
 -Y B_{m+1}/(4c)+L X_0 B_{m+1}/2 .
$$
The $B_{m+2}$ terms are $-X_0 B_{m+2}/(2c)-(m+2)(m+1)L^2 B_{m+2}/2$ and the $B_{m+3}$ term is $(m+3)L B_{m+3}$. Together with the leading harmonic this yields (C5) plus (C6), recovering the five-jet equation. In particular this entire test vanishes for $L=R=H=0$, with arbitrary $E$.

## 4. The fourth angular derivative at the following missing row

Suppose
$$
 h=P v^{4j}+L v^{4j+2}+R v^{4j+3}+E v^{4j+4}+H v^{4j+5}+O(v^{4j+6}),
                  \qquad j\ge1 .                              \tag{C7}
$$
The omitted coefficient of $v^{4j+1}$ is necessarily zero for a match with $h=O(v^{4j})$. In fact the term of degree $m+4j-1$ is canceled by a free trace, with no first correction in (C4), and $2(4j-1)>4j$. Thus the same open-arc argument as at the start of §3 applies to the product at $m+4j$.

Now $N=m+4j+4$, $a=m+1$, $c=N-1$. The necessary equation is
$$
      \mathcal B A+\mathcal P A+{\bf1}_{j=1}\mathcal Q A=0,        \tag{C8}
$$
where $\mathcal B$ is (C5) with these new $a,c$ and
$$
\begin{aligned}
 \mathcal P A={}&
 \frac{P[X_0Y-(a+1)Z]A}{8a(a+2)}
 +\frac{[X_0Y+(c-1)Z](PA)}{8c(c-2)}
 -\frac{Y(P X_0 A)+X_0(P Y A)}{8ac},\\
 \mathcal Q A={}&
  2P L A-\frac{m+5}{2a}P^2 X_0 A+P X_0(P A)
                  -\frac{m+3}{2c}X_0(P^2 A).
\end{aligned}
$$
In particular the principal fourth derivative coefficient in (C8) is
$-P(c-a-2)(c-a-4)/[4a(a+2)(c-2)c]$, so the angular derivatives cannot be suppressed.

Here are details of the elimination. Beyond degree $m$ every freely added resonant term has zero trace on the axes. Its first effect after wall substitution is at least at $m+4+4j-1=N-1$, and the next degree gets no term since $[v^{4j+1}]h=0$ and $t_{l,1}=0$. The forced trace at degree $N-1$ itself also cannot feed degree $N$. The original leading term contributes through $h T_{m-1} A$ alone, as a cubic $u$ power costs at least $3(4j-1)>4j+4$. For $B=B_{N-5}, C=B_{N-3}, D_*=B_{N-2}$ and $\iota={\bf1}_{j=1}$ one gets
$$
\begin{aligned}
 B&=-PA,\\
 C&=-LA+P X_0 A/(2a)-X_0(PA)/(2(c-2)),\\
 D_*&=-RA+P Y A/(4a)-Y(PA)/(4(c-2))-\iota (m+3)P B .
\end{aligned}
$$
Terms quadratic in the wall first occur at shift $2(4j-1)$ and hence only enter for $j=1$. In that case $N-5=m+3=1\bmod4$ and $N-3=m+5=3\bmod4$. Their first $u$ coefficients have opposite signs, respectively positive and negative times their trace coefficient.

The degree-$N$ trace, before eliminating $B,C,D_*$, is
$$
\begin{aligned}
 0={}&H A-\frac{R X_0 A}{2a}-\frac{L Y A}{4a}
  +\frac{P[X_0Y-(a+1)Z]A}{8a(a+2)}
  +\frac{[X_0Y-(c-1)Z]B}{8c(c-2)}
  -\frac{Y C}{4c}-\frac{X_0 D_*}{2c}\\
 &+\iota\big[(m+3)L B-P X_0 B/2-(m+5)P C\big].
\end{aligned}
$$
This follows from (C4), including the $t_{m+2,2}$ term on the first $u$ coefficient of $B$ when $j=1$. Substituting gives (C8). This derivation also shows that all earlier rows, up to $N-1$, can be solved formally for arbitrary smooth $A$ and arbitrary intermediate free resonant coefficients.

## 5. Proof of (C1)

Use $j=1$, $P=1$, $L=0$, $R=-4$. For a constant $P$ the $X_0$ coefficient contributed by $\mathcal Q$ is $-12P^2/(ac)$, canceled here by the $R$ term. The coefficient function $E$ disappears from (C8). At angular mode $e^{in\phi}$ put $T=1/4-n^2$, so $X_0=\lambda+T$, $Y=2(\lambda-T)$, $Z=-4T$. The multiplier in (C8) is
$$
 H+\frac{2[\lambda^2-T^2+(m^2+8m+13)T]}
              {(m+1)(m+3)(m+5)(m+7)}.                         \tag{C9}
$$
For fixed $m$ it is strictly largest at $n=0$. At $n=0$ and $\lambda=16$ the positive fraction decreases strictly as $m\ge2$ increases. For clarity put $y=(m+3)(m+5)$, so the denominator is $y(y-8)$ and the numerator is $2[256-1/16+(y-2)/4]$, a positive affine function of positive intercept. The maximum at $m=2,n=0$ is $2(256-1/16+33/4)/945=1409/2520$.

For $H$ strictly below the endpoint no nonzero $A$ exists. At the endpoint the only option for the first coefficient of any nontrivial phase is $m=2$ and $A$ real constant. Two real phases must be independent by their two incident sinusoids. Subtracting a constant multiple kills their leading constant and leaves a nontrivial phase with higher $m$, which has just been excluded. This proves the theorem.

## 6. A legal realization and exact scope

Write $\mu=X_x/|X|$ on the unit sphere, and use $h_{\rm rad}$ to distinguish the function of (2) from the parabolic graph. For example let $E(\phi)=\cos 3\phi+\tfrac12\sin 2\phi$ and $H=-1409/2520$. In (C1) first use just the polynomial shown. The conversion
$$
 \mu=\frac{(1+v)^2-(1+h)^2}{(1+v)^2+(1+h)^2},
 \qquad h_{\rm rad}=\frac{2\log(1+h)-\log(1-\mu)-\mu}{\mu^2}
$$
has $\partial_v\mu=1$ at zero. Its second expression extends smoothly to $1/2$. The Taylor polynomial through degree seven in $\mu$ has trigonometric-polynomial coefficients, by recursion with linear coefficient one. Substitute $\sin\phi=u_y/\sqrt{1-\mu^2}$ and $\cos\phi=u_z/\sqrt{1-\mu^2}$ into those coefficients and truncate again through degree seven, obtaining an ordinary polynomial $B(\mu,u_y,u_z)$ with $B(0,u_y,u_z)=1/2$. On the unit sphere use
$$
 h_{\rm rad}=\exp(-L_0\mu^8)
   \left[B(\mu,u_y,u_z)+\mu^8\int_0^\infty\frac{e^{-y}}{1+y\mu^2}\,dy\right].
$$
For fixed large $L_0$ this has supremum less than one since $|B-1/2|\le C|\mu|$, the integral is at most one, and $|\mu|e^{-L_0\mu^8}\le C L_0^{-1/8}$. The jet through order seven remains as required. Since $h_{\rm rad}$ is multiplied by $\mu^2$ in (2), this realizes (C1) through order nine.

Use (2) with these data, $\kappa=1$ and $b=4$. The positive smooth radial wall bounds a legal open ball up to diffeomorphism and has connected outside. The log ratio of opposite reflected radii is $2\mu+\mu^2(h_{\rm rad}-h_{\rm rad}\circ M)$, strictly of the sign of $\mu$ off the circle. Thus the two are distinct, with positive symmetric-difference volume, and the entire circle is exposed since the common exterior is the outside of the upper radial envelope. The side $u>h$ is fixed by the outward direction at the seam. The difference of the polar radii tends to $4(e-e^{-1})>\pi$ as $L_0$ increases. In particular the usual radial width test does not give this exclusion.

The integral is smooth by differentiation under the integral and has derivatives of order $l$ bounded by $l!\sqrt{l!}$. Indeed write the integrand apart from $e^{-y}$ as the mean of $(1\pm i\sqrt y\,\mu)^{-1}$ and apply Cauchy–Schwarz to $\int e^{-y}y^{l/2}dy$. These bounds with exponential constants pass through analytic chart operations and the graph conversion to tangent coordinates. For details, normalize absolute Taylor coefficients at each point by $\sqrt{l!}$ for total degree $l$, summing at fixed degree. In composition, $j!\prod_{i=1}^j n_i!\le l!$ for $n_i\ge1,\sum n_i=l$ (the multinomial counts at least the $j!$ distinct orders of the blocks). Thus the normalized coefficients are majorized by ordinary convergent scalar series composition. For an inverse local chart with uniformly bounded inverse linear part, isolate that part. The normalized inverse coefficients are majorized successively by the convergent solution of $w=C t+\sum_{j\ge2} C^{j+1}w^j$ near zero, by the same inequality and the coefficient recursion. This argument is applied at all points of small closed charts. Consequently Taylor's remainder gives the stronger bound with $C^{N+1}\sqrt{N!}$ in place of the weight in (10) at the orthogonal edge.

On the other hand, the integral has formal series $\sum_{l\ge0}(-1)^l l!\,\mu^{2l}$ of zero radius. The formal wall therefore contains no formal analytic transverse curve with nonzero $\mu$ derivative at the crossing. Such a curve could be reparametrized by $\mu$, its radius and direction would have convergent series, and solving the displayed radial equations for the integral would give a convergent series after removing finitely many powers. This rules out the analytic normal-arc premise of HT/author/spectrum-germ.md §1 at every point of the example. An all-flat parabolic perturbation satisfying (10) instead has such a formal arc and is a poor candidate in (2). The exact reflected parabola $v=0,u>0$ enters the fluid normally and goes to infinity where the $\mu<0$ wall radius is below $b$.

For comparison, the conditions through $m+7$ in the present example permit arbitrary smooth leading coefficient data for each of two phases at $m=2$, and all terms of the five-jet equation vanish. Thus (C8) supplies a strict additional obstruction at the level of the specified tests. This does not assert that lower rows were attained by the true field or that every other historical test fails. In particular the exclusion is local along a full fixed circle, and uses neither a prescribed room spectrum nor a proof that such walls can be constructed with an exact spectral cluster.

## 7. Reproduction and a corrected sign

The companion Python standard-library script **edge-order-check.py** independently forms symmetric homogeneous coefficients of the actual PDE (C2), without using the change $\mathscr T$. It solves each transverse Poisson equation with zero first two $u$ coefficients, symmetrizes the particular solution, then adds a symmetric harmonic term. The exact Laurent-polynomial cases include arbitrary intermediate free data, the nonlinear $j=1$ terms, and both families at higher $j$. **edge-order-check.txt** records the finite checks, which are separate from the proof for every $m$. The superseded **edge-v0-order-check.py** and its failed output document the sign error in the initial trial. The $m+3$ and $m+5$ first-$u$ signs are respectively positive and negative for the normalized traces. Reversing them would reverse $\mathcal Q$ and incorrectly suggest $R=+4$. All statements above use the corrected sign.
