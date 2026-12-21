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

