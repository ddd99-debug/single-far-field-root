Run_id: 20261221T145052Z_3b3fb039b47d. Statement: Work at wave number one with the sole incident plane $e^{iz}$ of coefficient one in $\mathbb R^3$. A material is a nonempty bounded path-connected open set, with compact connected one-sided smoothly embedded ($C^\infty$) complete boundary and connected exterior $G_D=\mathbb R^3\setminus\bar D$. Write $U_D$ for its total Helmholtz field, zero on the whole boundary, with Sommerfeld outgoing scattered part of leading term $e^{ir}F_D(\widehat X)/(4\pi r)$. Use $M(x,y,z)=(-x,y,z)$ and a material $A$ with $B=MA$. Suppose there is a single transverse right-angle seam $\Gamma\subset\{x=0\}$, a smooth closed curve. The envelope $O=\mathrm{int}\,\overline{A\cup B}$ has connected exterior $E$, the whole common fluid. The connected chamber $Q=B\setminus\bar A\subset\{x<0\}$ has faces $\Sigma=\partial B\cap G_A\cap\partial E$ and $I=\partial A\cap B$, smooth up to their common edge $\Gamma$. The exposed faces $\Sigma,M\Sigma$ with that edge form $\partial O$, and $I,M\Sigma$ with that edge form $\partial A$. Use the ordinary transverse sectors, so both $E$ and $Q$ have angle $\pi/2$ there. Assume $Q$ nonempty.


Assume $\Gamma$ is the circle of radius $b$ centered at the origin in the plane $x=0$ and the given signed orientation below holds. Use $Z$ for the outgoing total on $E$ with zero wall data and the prescribed unit incidence and $q$ for its derivative normal to the exposed face into $E$. By a physical match we mean equality of the full complex far fields of $A,MA$. Prove GC below. Check the genuine domain enlargement, collision equations with the three-dimensional cosine and the negative buried sign, estimates on perturbed complex target disks, uniform Taylor remainders for smooth real walls, holomorphic inversion and fifth-order improvement. The given coefficients and the nondegenerate leading term on the arc are assumptions, not consequences for arbitrary real walls. Only a conditional implication at a match is claimed.
# Automatic approach to the true buried characteristic from the whole physical union

## GC1. An envelope test including the fifth-order shift

Use the circular one-room mirror geometry, coefficient-one incidence, both actual exterior solutions and no hidden common fluid. Write $\rho=b+t$ and
$$
         u=(t+x)/\sqrt2,\quad a=(t-x)/\sqrt2,\qquad
             z_{\rm phys}+iy_{\rm phys}=\rho e^{i\theta}.
$$
Use the real signed graph $a=H(u,\theta)$ of $A$ at the rim. Its fluid side is $a>H(u,\theta)$. Write $H_+$ for the positive arm. Suppose
$$
 H(u,\theta)=A_3 u^3+B_4 u^4+C_5 u^5+D_6(\theta)u^6+O(u^7),
 \quad A_3=\frac1{4b^2},\quad B_4=-\frac{\sqrt2}{192 b^3},
                  \quad C_5=\frac1{120b^2}.                        \tag{GC.1}
$$
Use a closed angular interval in an open arc on which the actual exterior total $Z$ has leading term $c(\theta)u a$ with $|c|$ bounded below. The normalization of $c$ in this chapter includes the factor two from the cosine of twice the angle. For example the FA envelopes have this nondegeneracy around the whole circle. At a match the leading term can equivalently be read from the mixed second derivative at the real rim of either actual total. The two zero walls and the equation give the stated form when this derivative does not vanish. All functions in the argument are smooth up to the respective real walls. No angular analyticity assumption is made.

**Theorem GC.** In a physical match the actual $H_+$ at each such angle continues holomorphically in the complex meridian $v=X+iY$ on a punctured neighborhood restricted by
$$
        X>B_4 |Y|^4-2 C_5 |Y|^5+
              (3A_3 B_4+D_6(\theta)+\delta)|Y|^6                \tag{GC.2}
$$
for any fixed $\delta>0$. It has its full Taylor asymptotics there, with differentiated estimates on increasing $\delta$ by arbitrarily small fixed margins. The assertions are uniform on the compact interval. In particular, for the five-jet in the question **every** aperture
$$
              |\arg v|<\pi/2+\beta |v|^3+
                                  (2 C_5-\delta)|v|^4,\qquad
                             \beta=-B_4                          \tag{GC.3}
$$
is automatic for small enough $|v|$. This last assertion includes joint holomorphy on angular disks of radius $c_\delta |v|^4$ about the real angles, with the Taylor estimates specified below. Neither a fixed angular strip nor an excess with coefficient strictly greater than $\beta$ on $|v|^3$ follows from these statements.

There is an all-orders version. Fix $m\ge6$. In (GC.2) one can replace the boundary function by the degree $m$ polynomial in $y=|Y|$ of GC3 below plus $\delta y^m$. Its coefficients are determined solely by the real Taylor series of the positive graph and its angular derivatives. Up to and including degree eleven it is the series obtained by solving
$$
  v-H(s,\theta)=i\big(H(v,\theta)-s\big),
                    \qquad v=X+i y,\quad s=-y+O(y^2)             \tag{GC.4}
$$
formally with real $X,s$. Above degree eleven use the full three-dimensional maximization in GC3. Formula (GC.4) by itself would ignore the angular shift. On a condition of degree $m$ just stated, the holomorphic estimate holds jointly for complex angles within $c_{m,\delta}|v|^{m-1}$ of the specified real center, using Taylor polynomials in the real angular variable there to interpret the estimates. In particular derivatives of all fixed orders at real angles obey the differentiated Taylor estimates.

The zero graph, field derivatives on it, and hence the true pressure in its usual nonsingular graph chart have the same meridian continuations and asymptotics, on arbitrarily small fixed decreases in the clearance. For the pressure include the normalizing metric factor, taking the branch positive on the real arm. Failure of any of these necessary conditions for the fixed true exterior excludes all completions. This statement has no hypothesis of a bound on the derivatives of varying completions and gives no uniform margin over a sequence of such geometries.

. Proof:
# theorem thm:automatic_union_clearance

## statement
Work at wave number one with the sole incident plane $e^{iz}$ of coefficient one in $\mathbb R^3$. A material is a nonempty bounded path-connected open set, with compact connected one-sided smoothly embedded ($C^\infty$) complete boundary and connected exterior $G_D=\mathbb R^3\setminus\bar D$. Write $U_D$ for its total Helmholtz field, zero on the whole boundary, with Sommerfeld outgoing scattered part of leading term $e^{ir}F_D(\widehat X)/(4\pi r)$. Use $M(x,y,z)=(-x,y,z)$ and a material $A$ with $B=MA$. Suppose there is a single transverse right-angle seam $\Gamma\subset\{x=0\}$, a smooth closed curve. The envelope $O=\mathrm{int}\,\overline{A\cup B}$ has connected exterior $E$, the whole common fluid. The connected chamber $Q=B\setminus\bar A\subset\{x<0\}$ has faces $\Sigma=\partial B\cap G_A\cap\partial E$ and $I=\partial A\cap B$, smooth up to their common edge $\Gamma$. The exposed faces $\Sigma,M\Sigma$ with that edge form $\partial O$, and $I,M\Sigma$ with that edge form $\partial A$. Use the ordinary transverse sectors, so both $E$ and $Q$ have angle $\pi/2$ there. Assume $Q$ nonempty.


Assume $\Gamma$ is the circle of radius $b$ centered at the origin in the plane $x=0$ and the given signed orientation below holds. Use $Z$ for the outgoing total on $E$ with zero wall data and the prescribed unit incidence and $q$ for its derivative normal to the exposed face into $E$. By a physical match we mean equality of the full complex far fields of $A,MA$. Prove GC below. Check the genuine domain enlargement, collision equations with the three-dimensional cosine and the negative buried sign, estimates on perturbed complex target disks, uniform Taylor remainders for smooth real walls, holomorphic inversion and fifth-order improvement. The given coefficients and the nondegenerate leading term on the arc are assumptions, not consequences for arbitrary real walls. Only a conditional implication at a match is claimed.
# Automatic approach to the true buried characteristic from the whole physical union

## GC1. An envelope test including the fifth-order shift

Use the circular one-room mirror geometry, coefficient-one incidence, both actual exterior solutions and no hidden common fluid. Write $\rho=b+t$ and
$$
         u=(t+x)/\sqrt2,\quad a=(t-x)/\sqrt2,\qquad
             z_{\rm phys}+iy_{\rm phys}=\rho e^{i\theta}.
$$
Use the real signed graph $a=H(u,\theta)$ of $A$ at the rim. Its fluid side is $a>H(u,\theta)$. Write $H_+$ for the positive arm. Suppose
$$
 H(u,\theta)=A_3 u^3+B_4 u^4+C_5 u^5+D_6(\theta)u^6+O(u^7),
 \quad A_3=\frac1{4b^2},\quad B_4=-\frac{\sqrt2}{192 b^3},
                  \quad C_5=\frac1{120b^2}.                        \tag{GC.1}
$$
Use a closed angular interval in an open arc on which the actual exterior total $Z$ has leading term $c(\theta)u a$ with $|c|$ bounded below. The normalization of $c$ in this chapter includes the factor two from the cosine of twice the angle. For example the FA envelopes have this nondegeneracy around the whole circle. At a match the leading term can equivalently be read from the mixed second derivative at the real rim of either actual total. The two zero walls and the equation give the stated form when this derivative does not vanish. All functions in the argument are smooth up to the respective real walls. No angular analyticity assumption is made.

**Theorem GC.** In a physical match the actual $H_+$ at each such angle continues holomorphically in the complex meridian $v=X+iY$ on a punctured neighborhood restricted by
$$
        X>B_4 |Y|^4-2 C_5 |Y|^5+
              (3A_3 B_4+D_6(\theta)+\delta)|Y|^6                \tag{GC.2}
$$
for any fixed $\delta>0$. It has its full Taylor asymptotics there, with differentiated estimates on increasing $\delta$ by arbitrarily small fixed margins. The assertions are uniform on the compact interval. In particular, for the five-jet in the question **every** aperture
$$
              |\arg v|<\pi/2+\beta |v|^3+
                                  (2 C_5-\delta)|v|^4,\qquad
                             \beta=-B_4                          \tag{GC.3}
$$
is automatic for small enough $|v|$. This last assertion includes joint holomorphy on angular disks of radius $c_\delta |v|^4$ about the real angles, with the Taylor estimates specified below. Neither a fixed angular strip nor an excess with coefficient strictly greater than $\beta$ on $|v|^3$ follows from these statements.

There is an all-orders version. Fix $m\ge6$. In (GC.2) one can replace the boundary function by the degree $m$ polynomial in $y=|Y|$ of GC3 below plus $\delta y^m$. Its coefficients are determined solely by the real Taylor series of the positive graph and its angular derivatives. Up to and including degree eleven it is the series obtained by solving
$$
  v-H(s,\theta)=i\big(H(v,\theta)-s\big),
                    \qquad v=X+i y,\quad s=-y+O(y^2)             \tag{GC.4}
$$
formally with real $X,s$. Above degree eleven use the full three-dimensional maximization in GC3. Formula (GC.4) by itself would ignore the angular shift. On a condition of degree $m$ just stated, the holomorphic estimate holds jointly for complex angles within $c_{m,\delta}|v|^{m-1}$ of the specified real center, using Taylor polynomials in the real angular variable there to interpret the estimates. In particular derivatives of all fixed orders at real angles obey the differentiated Taylor estimates.

The zero graph, field derivatives on it, and hence the true pressure in its usual nonsingular graph chart have the same meridian continuations and asymptotics, on arbitrarily small fixed decreases in the clearance. For the pressure include the normalizing metric factor, taking the branch positive on the real arm. Failure of any of these necessary conditions for the fixed true exterior excludes all completions. This statement has no hypothesis of a bound on the derivatives of varying completions and gives no uniform margin over a sequence of such geometries.

## proof
# Automatic approach to the true buried characteristic from the whole physical union

## GC1. An envelope test including the fifth-order shift

Use the circular one-room mirror geometry, coefficient-one incidence, both actual exterior solutions and no hidden common fluid. Write $\rho=b+t$ and
$$
         u=(t+x)/\sqrt2,\quad a=(t-x)/\sqrt2,\qquad
             z_{\rm phys}+iy_{\rm phys}=\rho e^{i\theta}.
$$
Use the real signed graph $a=H(u,\theta)$ of $A$ at the rim. Its fluid side is $a>H(u,\theta)$. Write $H_+$ for the positive arm. Suppose
$$
 H(u,\theta)=A_3 u^3+B_4 u^4+C_5 u^5+D_6(\theta)u^6+O(u^7),
 \quad A_3=\frac1{4b^2},\quad B_4=-\frac{\sqrt2}{192 b^3},
                  \quad C_5=\frac1{120b^2}.                        \tag{GC.1}
$$
Use a closed angular interval in an open arc on which the actual exterior total $Z$ has leading term $c(\theta)u a$ with $|c|$ bounded below. The normalization of $c$ in this chapter includes the factor two from the cosine of twice the angle. For example the FA envelopes have this nondegeneracy around the whole circle. At a match the leading term can equivalently be read from the mixed second derivative at the real rim of either actual total. The two zero walls and the equation give the stated form when this derivative does not vanish. All functions in the argument are smooth up to the respective real walls. No angular analyticity assumption is made.

**Theorem GC.** In a physical match the actual $H_+$ at each such angle continues holomorphically in the complex meridian $v=X+iY$ on a punctured neighborhood restricted by
$$
        X>B_4 |Y|^4-2 C_5 |Y|^5+
              (3A_3 B_4+D_6(\theta)+\delta)|Y|^6                \tag{GC.2}
$$
for any fixed $\delta>0$. It has its full Taylor asymptotics there, with differentiated estimates on increasing $\delta$ by arbitrarily small fixed margins. The assertions are uniform on the compact interval. In particular, for the five-jet in the question **every** aperture
$$
              |\arg v|<\pi/2+\beta |v|^3+
                                  (2 C_5-\delta)|v|^4,\qquad
                             \beta=-B_4                          \tag{GC.3}
$$
is automatic for small enough $|v|$. This last assertion includes joint holomorphy on angular disks of radius $c_\delta |v|^4$ about the real angles, with the Taylor estimates specified below. Neither a fixed angular strip nor an excess with coefficient strictly greater than $\beta$ on $|v|^3$ follows from these statements.

There is an all-orders version. Fix $m\ge6$. In (GC.2) one can replace the boundary function by the degree $m$ polynomial in $y=|Y|$ of GC3 below plus $\delta y^m$. Its coefficients are determined solely by the real Taylor series of the positive graph and its angular derivatives. Up to and including degree eleven it is the series obtained by solving
$$
  v-H(s,\theta)=i\big(H(v,\theta)-s\big),
                    \qquad v=X+i y,\quad s=-y+O(y^2)             \tag{GC.4}
$$
formally with real $X,s$. Above degree eleven use the full three-dimensional maximization in GC3. Formula (GC.4) by itself would ignore the angular shift. On a condition of degree $m$ just stated, the holomorphic estimate holds jointly for complex angles within $c_{m,\delta}|v|^{m-1}$ of the specified real center, using Taylor polynomials in the real angular variable there to interpret the estimates. In particular derivatives of all fixed orders at real angles obey the differentiated Taylor estimates.

The zero graph, field derivatives on it, and hence the true pressure in its usual nonsingular graph chart have the same meridian continuations and asymptotics, on arbitrarily small fixed decreases in the clearance. For the pressure include the normalizing metric factor, taking the branch positive on the real arm. Failure of any of these necessary conditions for the fixed true exterior excludes all completions. This statement has no hypothesis of a bound on the derivatives of varying completions and gives no uniform margin over a sequence of such geometries.

## GC2. Green representation in the larger fluid

In a match Rellich and continuation give equality on the unbounded common fluid, the whole intersection here. The totals define a single Helmholtz field $W$ in $G_A\cup G_B$. It agrees with $Z$ on $E$ by exterior uniqueness. Along the two walls through the rim it has the same jets, obtained from ordinary smooth boundary regularity on each side and agreement in $E$. Taylor estimates of arbitrary order thus hold on the closed fluid sectors. In this union the only actual boundary portions near the rim are
$$
       (u',a')=(H(s,\theta'),s),\qquad
       (u',a')=(s,H(s,\theta')), \qquad s<0.                    \tag{GC.5}
$$
In particular the first parametrization is **not** used for $s>0$. The open exposed portions have become interior zero walls. We will find the complex root near the first of the exposed parameterizations written as $a=H_+(u,\theta)$, $u>0$.

At a real rim center with angle $\theta$ use the ball of radius $8r_0$ intersected with this fluid, where $r_0$ will be comparable with $|v|$. It is a Lipschitz domain with piecewise smooth boundary for small $r_0$. The wall pieces and the rim meet the sphere transversely where needed, as also follows by rescaling to the tangent wedge. For a complex evaluation point $(u,a,\vartheta)=(v,a,\vartheta)$ in the analytic cylindrical parametrization, put
$$
 F=(v-u')^2+(a-a')^2+
                        2\rho\rho'(1-\cos(\vartheta-\theta')),
 \qquad \rho=b+(v+a)/\sqrt2 .                                    \tag{GC.6}
$$
This is the bilinear squared distance to the real integration point. Use the Helmholtz representation with kernel $\exp(i\sqrt F)/(4\pi\sqrt F)$ and its real source normal derivative, not a harmonic lift with an additional freely varying real coordinate. For $r_0/2<|v|<2r_0$ and the small transverse disks specified below, the spherical part has $\Re F\ge c r_0^2$. Indeed the complex offset from the center has Hermitian length at most $2r_0+o(r_0)$. We prove a power lower bound for $|F|$ on the wall pieces. There is no need for data regularity at an artificial boundary junction: Green's formula follows by the usual weak identity or by deleting shrinking tubes about the edges, using bounded fields and first derivatives.

Use first $Y=y>0$ with $y$ comparable to $r=|v|$, and $\vartheta=\theta$ real. Set $a=P(v,\theta)$, where $P$ is the Taylor polynomial of $H$ through any fixed order at least $m+2$. In the rigorous argument we allow all values
$$
      |a-P(v,\theta)|<d r^m,\qquad |\vartheta-\theta|<d r^{m-1}   \tag{GC.7}
$$
with small $d>0$. The change in $F$ on the cap from these disks is bounded by $C d r^m$ since angular separations are $O(r)$ and the term from the $a$ disk alone costs $O(d r^{m+1})$. We first obtain a better angular bound near the only dangerous point, then include both disks. Negative imaginary arguments give the same geometric estimates by complex conjugation of the **polynomials and distances**. The actual field is not conjugated in its holomorphic continuation.

## GC3. Locating the closest obstruction using both wall pieces

Write $\lambda=\theta'-\theta$ with the local real determination. For the unperturbed evaluation let $a_R=\Re P$, $a_I=\Im P$. The exact imaginary equation divided by $2y$ is
$$
    J=X-u'+(a_R-a')a_I/y+
             \frac{\rho'}{\sqrt2}(1+a_I/y)(1-\cos\lambda).        \tag{GC.8}
$$
Here $a_I/y=O(r^2)$. The last term is positive off the central meridian. We describe the only possible small values of (GC.6) on the allowed side $X\ge-C r^4$.

If a sequence had $|F|=o(r^{m+1})$ including the perturbations, first pass to scaled subsequences. For $X$ positive comparable with $r$ the leading meridian square has nonzero imaginary part when $y/r$ stays positive, since $u'\le O(r^3)$ on both pieces, and positive real part after addition of the other squared distances when $y=o(r)$. Thus $X=o(r)$ and $y\sim r$. On the second piece (GC.8) gives
$$
             J\ge -C r^4+|s|+c\lambda^2
$$
after increasing $C$, as $a'=O(r^3)$ there. Consequently $|s|=O(r^4)$ and $\lambda=O(r^2)$, contradicting $\Re F=o(r^2)$. On the first piece (GC.8) implies $X\le C r^3$ and $\lambda^2\le C r^3$. From the real equation $s/y\to-1$. This proves localization for any such sequence.

For the first piece set $s=y\sigma$, $\lambda=y l$, $X=y\xi$. For the unperturbed target solve
$$
                 \Re F/y^2=0,\qquad J/y=0                         \tag{GC.9}
$$
for $\sigma,\xi$ near $(-1,0)$ as functions of $y,l,\theta$. The equations extend smoothly to $y=0$, with values
$$
                 \xi^2-1+\sigma^2+b^2 l^2,\qquad \xi .
$$
Thus the inverse exists with a uniform Lipschitz bound for small $y,l$ on the chosen arc. Write $X_*(y,l,\theta)=y\xi_*(y,l,\theta)$. The leading equation in (GC.8) gives, with fixed derivatives in $l$,
$$
       X_*=-\frac{b}{2\sqrt2}y^2 l^2+O(y^3).
$$
Therefore $X_*/y^2$ has a unique smooth maximizer $l_*(y,\theta)$ near zero, with uniform strict concavity there. Define
$$
             K(y,\theta)=X_*(y,l_*(y,\theta),\theta).             \tag{GC.10}
$$
Use its Taylor polynomial $K_m$ in $y$ for the all-orders statement. This is a prescription by real implicit equations, involving only the indicated jets. Replacing $P$ by a longer Taylor polynomial changes $K$ by $O(y^{m+3})$ or smaller for the above length: a displacement of the target by $O(y^{m+3})$ changes (GC.9) by $O(y^{m+2})$, followed by multiplication by $y$ for $X_*$, with the same bound after maximization. The derivatives needed for each fixed coefficient of (GC.10) use only finite jets on the wall, the same on both sides of the seam.

In fact $\partial_l X_*(y,0,\theta)=O(y^7)$. In (GC.9) the explicit angular derivative of the cosine term vanishes at zero offset and the wall derivative costs $yH_\theta(y\sigma,\theta)=O(y^7)$ before scaling, since the first five coefficients are constant. Hence $l_*=O(y^5)$ and
$$
                        K=X_*(y,0,\theta)+O(y^{12}).
$$
At zero offset (GC.6) factors. The factor for $s\sim-y$ gives (GC.4). With $v=X+iy$, one can use $X=H(s,\theta)-\Im P(v,\theta)$ and $s=\Re P(v,\theta)-y$. Thus $X=O(y^4)$ by cubic cancellation, $s=-y+B_4 y^4+O(y^6)$, and
$$
 X_*(y,0,\theta)
         =B_4 y^4-2C_5 y^5+(3A_3 B_4+D_6(\theta))y^6+O(y^7).
$$
For instance $\Im P=-A_3y^3+C_5 y^5+O(y^7)$ and the shifted cube produces $3A_3 B_4 y^6$. The opposite sign in (GC.4) would have given $s\sim+y$ and the fifth-order term $+2C_5 y^5$. This is why enlarging the actual domain to the union was needed. The optional finite symbolic check is not used in the proof.

To include (GC.7), suppose $|F|=o(y^{m+1})$ in the localized sequence. The exact unperturbed equations (GC.9) at those parameters have residual bounded by
$$
       o(y^{m-1})+ C(d y^{m-1}+d |l|y^{m-2}+d^2 y^{2m-4}) .
$$
Indeed the angle perturbation changes the cosine by at most $C(d y^{m-1}|\lambda|+d^2 y^{2m-2})$. Therefore the inverse bound and concavity give
$$
 X\le K-c y^2(l-l_*)^2+o(y^m)+
            C(d y^m+d |l|y^{m-1}+d^2 y^{2m-3}).
$$
The linear term in $|l-l_*|$ is absorbed at cost $C d^2 y^{2m-4}$, and $|l_*|=O(y^5)$. This contradicts $X>K_m+\delta y^m$ for $d$ sufficiently small. Thus $|F|\ge c_{m,\delta} r^{m+1}$ throughout the required disks for all sufficiently small $r$. All estimates are uniform by compactness of the real centers, including the preceding scaled contradiction argument.

## GC4. Recovering the actual continuation

Fix the clearance and, if needed, use a slightly smaller positive one in the preceding estimates. For each band $r_0/2<|v|<2r_0$ the restricted meridian domain is simply connected. At each modulus the two limiting angles are the only crossings near the imaginary rays by the nonzero derivative of the real part there and the $O(y^3)$ derivative bound on the boundary polynomial. The connected part through the positive ray is the indicated interval of arguments with no further pieces, by the signs off those neighborhoods. The disks (GC.7) give a simply connected bundle there, by centering and rescaling. At each real source point continue the square root of $F$ from its positive values at real evaluation points, consistently throughout this bundle. The branch and its source derivatives are continuous along the smooth boundary pieces by continuation, with uniqueness from the initial determination. The lower bound in GC3 gives at most polynomial costs in $1/r_0$ for the kernels and every fixed derivative. Green's formula therefore defines a holomorphic solution agreeing with the true field on the real open part. Overlapping bands with the same center agree by holomorphic uniqueness. There is no assumed continuation past the physical negative wall.

For clarity the field has the full Taylor estimates on these evaluation sets even though the denominator lower bound can be of very high finite order. At the center subtract a local analytic Helmholtz solution having the same Taylor coefficients as $W$ through a prescribed high degree $N$. Such a solution can be given explicitly using Cartesian coordinates in a centered orthonormal frame. For restrictions to one plane take the polynomials of degree $N,N-1$ of the value and the normal derivative. In the normal variable $s'$ sum the even and odd series with terms
$$
      \frac{(s')^{2j+l}}{(2j+l)!}(-1-\Delta_{\parallel})^j P_l,
                            \qquad l=0,1 .
$$
They converge with all derivatives in bounded complex sets since the tangential Laplacian on the finite polynomial space is nilpotent, and give the required jets by the equation. The estimates on any fixed bounded set are uniform in the real centers at fixed $N$. Apply the Green representation to the difference, whose boundary values and first derivatives are $O(r_0^{N+1})$ and $O(r_0^N)$ by ordinary smoothness on the real sides. For any fixed number of differentiated estimates the powers lost in the kernel bounds are independent of $N$. Taking $N$ large and then expanding the analytic comparison solution to the desired order proves all the claimed estimates for the field, also in the analytic cylindrical chart. These are the ordinary multivariable Taylor estimates at the real center in $v,a,\vartheta-\theta$.

In (GC.7) the derivative of this field with respect to $a$ is $c(\theta)v+O(r^2)$. At $a=P(v,\theta)$ its value is $o(r^{m+1})$: the formal trace vanishes identically for the Taylor series of $H$, and the angular shift changes that series only from degree six in $v$ on, by $O(r^6 |\vartheta-\theta|)$ to every needed finite order. The formal vanishing holds by the exposed zero wall and the same Taylor jets, including angular derivatives. Thus there is a unique root in the stated $a$ disk by Rouché's theorem, simple and holomorphic in $(v,\vartheta)$. On the real positive ray with real angles it is the true graph by simplicity and its Taylor estimate. This also shows consistency for neighboring centers and bands by uniqueness. More explicitly on a common open meridian interval the two angular disks with real centers, when overlapping, have common real angles. The root germs agree for these angles by continuation from the real ray, first at the angular centers and then at nearby angles using the same disks and the true root on the positive real axis. At fixed $|v|$ one may decrease $|\arg v|$ toward zero inside both sets, keeping the overlapping angle disks. This proves consistency along the overlap, with no need for an analytic dependence on the choice of center.

To read the expansion through any higher order, evaluate at the Taylor polynomial of $H$ including angular terms through sufficiently high degree. It still lies inside the $a$ disk by the same estimates. Its formal residual is zero up to the requested order by using sufficiently many coefficients. Divide by the integrated $a$ derivative on the segment to the actual root, of size bounded below by a constant times $r$ by the uniform leading term. This gives the value expansion to arbitrary order. Derivatives follow by Cauchy estimates with polynomial costs on decreasing disks and increasing $\delta$ slightly. One has meridian disks of radius comparable to $r^m$ in the wider domain by the defining inequality near the limiting angles, and larger clearance elsewhere. This argument also gives the conclusions for the physical pressure by the chain rule and the analytic normalizing square root.

The proof of GC3 and this continuation work also with $m=5$ using the Taylor polynomial of (GC.10) through degree five. In fact all scaled perturbation costs still have the stated powers, including $2m-4>m$, and the angular disk of radius $d r^4$ fits the root argument above. Since $Y=r+O(r^7)$ at the upper angular endpoint of (GC.3) and $X=B_4 r^4-(2C_5-\delta)r^5+O(r^{10})$, one can use the clearance $\delta/2$ at degree five (with $|Y|$ at the other endpoint). This proves (GC.3).

The forced continuation is a one-sided necessary condition. A real collision of the Green denominator need not be a singularity of its integral. A second continuation argument is required to pass to the other side. In particular the gain in (GC.3) is of order $r^4$ in the angular bound and cannot be used as a fixed increase of the coefficient of $r^3$.


Use AGENTS.md to verify the above proof for the statement.