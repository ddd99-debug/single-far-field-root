Run_id: 20261221T112459Z_1167524dfe33. Statement: In $\mathbb R^3$ let $A$ be a bounded connected material, a nonempty open set with compact connected embedded one-sided $C^\infty$ wall and connected own exterior $G_A$. Let $M(x,y,z)=(-x,y,z)$, $B=MA$ and assume that $G_A$ splits exactly into the open connected room $Q=B\setminus\bar A$ in $x<0$, the connected exterior $E$ of the envelope $\mathrm{int}\,\overline{A\cup B}$, and their open interface $\Sigma$. The other face of $Q$ is $I=\partial A\cap B$. The two faces on $E$ are $\Sigma,M\Sigma$, the two on $\partial A$ are $I,M\Sigma$. The indicated faces are smooth up to the one common circular right-angle rim. Use only $p=e^{iz}$, coefficient one, with $(\Delta+1)U=0$, full zero Dirichlet trace and Sommerfeld outgoing scattered part on each exterior, writing $Z$ for the actual exterior total on $E$. On $\Sigma$ let $q=\partial_\nu Z$ from $E$ in the direction out of $Q$, and $g=(\Re q,\Im q)$. In (1) below $v_j$ solves the Helmholtz equation in $Q$, zero on $I$, $\partial_\nu v_j+C\gamma v_j=g_j$ on $\Sigma$, where $\gamma$ is trace there and $C=R+iH$ for bounded real symmetric $L^2$ operators acting by complex linear extension with $H$ strictly positive coercive. Put $V_{ij}=\int_\Sigma g_i\gamma v_j$. Here a match means equality of the two full complex far fields at every observation direction with normalization $e^{ir}/(4\pi r)$. Only the physical setting in this preamble is needed. The optional five-jet has $H_+(u,\theta)=u^3/(4b^2)+O(u^4)$ at the low orders in question.

# No hidden monodromy for two matching quadratures on sufficiently wide meridian sectors

Use the three-dimensional circular crossing with $x$ transverse to the mirror plane, $\rho e^{i\theta}=z_{\rm phys}+iy$, $t=\rho-b$, $u=(t+x)/\sqrt2$, $a=(t-x)/\sqrt2$, $b>0$. Write $z=t+i x,\ w=t-i x$ as **independent** complex variables, with marked arguments on the universal cover. The meridian angle is $\arg z$ on a physical slice with opposite marked arguments. Let $Y$ be the pair of real quadratures of $\sqrt{\rho/b}\,Z$ continued from the common exterior, with $Z$ the true sound-soft exterior total of the envelope under the unit plane $e^{iz_{\rm phys}}$ at frequency one. The following assertion is local and also holds for any such real pair under the analytic hypotheses below.

Assume $Y$ is holomorphic for $0<|z|,|w|<r_*$ and
$$
    |\arg z|,|\arg w|<T,\qquad T>3\pi/2,                            \tag{U1}
$$
with $\theta$ in a fixed complex neighborhood of the real circle, $Y(z,w)=Y(w,z)$ and
$$
        4Y_{zw}=-L(z,w)Y,\qquad
 L(z,w)=1+(b+(z+w)/2)^{-2}(\partial_\theta^2+1/4).
$$
Suppose it has ordinary joint power asymptotics to all orders at the vertex with uniform remainders on smaller products (orders in $|z|+|w|$), including one-variable limits on the axes, the same series on all sheets. Assume the leading term is $c(\theta)(z^2+w^2)/2$, the cubic term is zero, and the fourth-degree term is
$$
     -\frac1{24} L(0,0)c\,(z^3w+zw^3)+\beta(\theta)c\,(z^4+w^4).
                                                                    \tag{U2}
$$
These are the low orders for the specified five-jet. Assume at one real angle $\theta_0$ one has
$$
 c(\theta_0)\ne0,\quad
 \omega(\theta_0)=0,\quad\omega'(\theta_0)\ne0,\qquad
                      \omega=\det(c,\partial_\theta c).
                                                                    \tag{U3}
$$

Assume both components vanish on the physical positive arm $a=H_+(u,\theta)=O(u^2)$, $u>0$, near the seam. Suppose that on a negative arm $a=H_-(u,\theta)=O(u^2)$, $u<0$, they also vanish, using the short continuation with $\arg z$ near $-3\pi/4$, $\arg w$ near $3\pi/4$. Only a neighborhood of $\theta_0$ is needed for the two trace conditions. By symmetry the reflected conditions hold. Then the field has a **single-valued holomorphic extension through the vertex**, jointly with the angular variable. In particular the two wall arms are the same real analytic germ near $(0,\theta_0)$. The same conclusion for the graphs holds along any part of the seam with $c\ne0$ where the two zero conditions hold.

For an actual legal mirror match with the indicated field hypotheses the additional negative trace is forced. Hence even an outer face analytic at every open point, with every physical logarithmic obstruction removed, cannot admit a matching completion in this sector class if its germ at that angle is nonanalytic. The result imposes a sector and phase hypothesis, and does not assert that a general physical match has this sector property.
. Proof:
# theorem thm:wide_sector_removability

## statement
In $\mathbb R^3$ let $A$ be a bounded connected material, a nonempty open set with compact connected embedded one-sided $C^\infty$ wall and connected own exterior $G_A$. Let $M(x,y,z)=(-x,y,z)$, $B=MA$ and assume that $G_A$ splits exactly into the open connected room $Q=B\setminus\bar A$ in $x<0$, the connected exterior $E$ of the envelope $\mathrm{int}\,\overline{A\cup B}$, and their open interface $\Sigma$. The other face of $Q$ is $I=\partial A\cap B$. The two faces on $E$ are $\Sigma,M\Sigma$, the two on $\partial A$ are $I,M\Sigma$. The indicated faces are smooth up to the one common circular right-angle rim. Use only $p=e^{iz}$, coefficient one, with $(\Delta+1)U=0$, full zero Dirichlet trace and Sommerfeld outgoing scattered part on each exterior, writing $Z$ for the actual exterior total on $E$. On $\Sigma$ let $q=\partial_\nu Z$ from $E$ in the direction out of $Q$, and $g=(\Re q,\Im q)$. In (1) below $v_j$ solves the Helmholtz equation in $Q$, zero on $I$, $\partial_\nu v_j+C\gamma v_j=g_j$ on $\Sigma$, where $\gamma$ is trace there and $C=R+iH$ for bounded real symmetric $L^2$ operators acting by complex linear extension with $H$ strictly positive coercive. Put $V_{ij}=\int_\Sigma g_i\gamma v_j$. Here a match means equality of the two full complex far fields at every observation direction with normalization $e^{ir}/(4\pi r)$. Only the physical setting in this preamble is needed. The optional five-jet has $H_+(u,\theta)=u^3/(4b^2)+O(u^4)$ at the low orders in question.

# No hidden monodromy for two matching quadratures on sufficiently wide meridian sectors

Use the three-dimensional circular crossing with $x$ transverse to the mirror plane, $\rho e^{i\theta}=z_{\rm phys}+iy$, $t=\rho-b$, $u=(t+x)/\sqrt2$, $a=(t-x)/\sqrt2$, $b>0$. Write $z=t+i x,\ w=t-i x$ as **independent** complex variables, with marked arguments on the universal cover. The meridian angle is $\arg z$ on a physical slice with opposite marked arguments. Let $Y$ be the pair of real quadratures of $\sqrt{\rho/b}\,Z$ continued from the common exterior, with $Z$ the true sound-soft exterior total of the envelope under the unit plane $e^{iz_{\rm phys}}$ at frequency one. The following assertion is local and also holds for any such real pair under the analytic hypotheses below.

Assume $Y$ is holomorphic for $0<|z|,|w|<r_*$ and
$$
    |\arg z|,|\arg w|<T,\qquad T>3\pi/2,                            \tag{U1}
$$
with $\theta$ in a fixed complex neighborhood of the real circle, $Y(z,w)=Y(w,z)$ and
$$
        4Y_{zw}=-L(z,w)Y,\qquad
 L(z,w)=1+(b+(z+w)/2)^{-2}(\partial_\theta^2+1/4).
$$
Suppose it has ordinary joint power asymptotics to all orders at the vertex with uniform remainders on smaller products (orders in $|z|+|w|$), including one-variable limits on the axes, the same series on all sheets. Assume the leading term is $c(\theta)(z^2+w^2)/2$, the cubic term is zero, and the fourth-degree term is
$$
     -\frac1{24} L(0,0)c\,(z^3w+zw^3)+\beta(\theta)c\,(z^4+w^4).
                                                                    \tag{U2}
$$
These are the low orders for the specified five-jet. Assume at one real angle $\theta_0$ one has
$$
 c(\theta_0)\ne0,\quad
 \omega(\theta_0)=0,\quad\omega'(\theta_0)\ne0,\qquad
                      \omega=\det(c,\partial_\theta c).
                                                                    \tag{U3}
$$

Assume both components vanish on the physical positive arm $a=H_+(u,\theta)=O(u^2)$, $u>0$, near the seam. Suppose that on a negative arm $a=H_-(u,\theta)=O(u^2)$, $u<0$, they also vanish, using the short continuation with $\arg z$ near $-3\pi/4$, $\arg w$ near $3\pi/4$. Only a neighborhood of $\theta_0$ is needed for the two trace conditions. By symmetry the reflected conditions hold. Then the field has a **single-valued holomorphic extension through the vertex**, jointly with the angular variable. In particular the two wall arms are the same real analytic germ near $(0,\theta_0)$. The same conclusion for the graphs holds along any part of the seam with $c\ne0$ where the two zero conditions hold.

For an actual legal mirror match with the indicated field hypotheses the additional negative trace is forced. Hence even an outer face analytic at every open point, with every physical logarithmic obstruction removed, cannot admit a matching completion in this sector class if its germ at that angle is nonanalytic. The result imposes a sector and phase hypothesis, and does not assert that a general physical match has this sector property.

## proof
## U1. Two roots for the same pair of sheets

Use a real rotation of the two components so that $c_1(\theta_0)\ne0$, preserving $\omega$. Work near this angle. Joint asymptotics and interior Cauchy estimates on slightly smaller sectors give all needed angular derivatives and scaled derivatives for $|z|\asymp|w|$. One-variable limits at a fixed other variable are taken on the indicated sectors. In fact the equation and boundedness on a smaller angular disk bound $Y_{zw}$ uniformly. Thus $Y_z$ has a limit at $w=0$ for fixed $z$ by integration, independent of sheet because the sectors are connected by arcs of length $O(|w|)$, and likewise with variables exchanged. Passing to the limit along a segment in the other variable identifies the axis functions. Symmetry and the zero vertex value give
$$
 Y(z,w)=A(z)+A(w)-\frac14\int_0^z\int_0^w L(s,t)Y(s,t)\,dt\,ds,
 \qquad A(z)=Y(z,0).                                               \tag{U4}
$$
Radial paths on the specified sheets are used throughout.

Fix $D_0$ with $\pi/2<D_0<\min(\pi,T-\pi)$. Take the first mark of $z$ to be $-\pi+\varphi$, $|\varphi|\le D_0$, and write $z^\uparrow$ for the mark advanced by $2\pi$. Use the same complex number, at marks $-\pi/2+\varphi$ and $\pi/2+\varphi$ respectively for $w$ near $i z$ and $-i z$, meaning in each case the mark near the indicated argument of $\lambda z$ for $\lambda=i,-i$. We will compare at the **same** second variable without changing its mark.

For either sheet of $z$ and either mark of $w$ there is, by the first component, a unique root near $w=\lambda z$. It has $w=\lambda z+O(z^3)$, jointly holomorphic in the sector and angle. Indeed divide the first component by $z^2$ and use the variable $w/z$ on a small circle about $\lambda$, where the limit has a simple enclosed zero with uniform margin. The cubic term is zero. The assertions follow by the argument principle and implicit function theorem. Both components vanish at **all four** such roots. Here is the continuation argument. In each case use the connected intersection of the two argument intervals with the specified relative mark, shrinking by a common small margin. It contains the physical starting ray listed below as well as the required comparison sector. The continuation starts at the actual root near that ray, with an open set of real angles. For each fixed real angle the zero identity along the real wall continues by the one-variable identity theorem, then by analyticity in angle.
$$
 \begin{array}{c|c|c|c}
  \text{first mark}&\lambda & \arg w-\arg z\ \text{at leading order}
                  &\text{starting ray }(\arg z,\arg w)\\ \hline
   -\pi+\varphi&i & \pi/2 &(-\pi/4,\pi/4)\\
   -\pi+\varphi&-i& 3\pi/2&(-3\pi/4,3\pi/4)\\
    \pi+\varphi&i &-3\pi/2&(3\pi/4,-3\pi/4)\\
    \pi+\varphi&-i&-\pi/2&(\pi/4,-\pi/4)
 \end{array}
$$
The starting rays mean the tangent rays. Actual arguments can differ from these by $O(|z|)$.

Denote the roots at the first and advanced marks by $B_\lambda(z,\theta),C_\lambda(z,\theta)$ respectively. Put
$$
 K=Y(z^\uparrow,w)-Y(z,w),\qquad f=A(z^\uparrow)-A(z).
$$
The function $f$ is flat, meaning bounded by every power of $|z|$ uniformly on closed smaller products. At $w=B_\lambda$ the vector $K$ is proportional to
$$
 P_\lambda=\frac{1}{\lambda z}\int_0^1
 Y_w(z^\uparrow,C_\lambda+t(B_\lambda-C_\lambda))\,dt .
$$
This is true also for coincident roots. Thus $\det(P_\lambda,K(z,B_\lambda))=0$. The Taylor information gives
$$
 P_\lambda=c+O(z^2),\qquad
 \det(c,P_\lambda)=\frac{z^2}{12\lambda b^2}\omega'+O(z^3).           \tag{U5}
$$
In fact the derivative of $-(z^3w+zw^3)/24$ at $w=\lambda z$ is $z^3/12$. The leading displacement and the last term of (U2) contribute only parallel vectors at this order. Here $\det(c,c'')=\omega'$. The error bounds hold on a fixed complex angular neighborhood, including after removal of the displayed powers.

## U2. The angular transport equation and its error

Choose $d=(0,1/c_1)^{\mathsf T}$ so $\det(c,d)=1$. Decompose $f=c u+d v$, using scalar functions $u,v$ in the remainder of this proof, independently of the geometric coordinate $u$ of the assertion. Use the local complex angular coordinate $\xi=\omega(\theta)$ from (U3), and set
$$
 {\cal T}h(z)=\int_0^1 h(tz)\,dt,\qquad L_0=L(0,0).
$$

The constant term in the iterated equation (U4) for $K$ is $f(z)$ alone. Its one-integral correction, to leading order at $w=B_\lambda$, is $-\lambda z^2 L_0{\cal T}f/4$. Consequently the two exact determinant equations take the form
$$
 0=v-\frac{z^2}{12\lambda b^2}\omega' u
             -\frac{\lambda z^2}{4}\det(c,L_0{\cal T}f)+E_\lambda .   \tag{U6}
$$
The errors here include the $O(z^2)v$ term. Subtract the two equations and use $1/\lambda=-\lambda$ and
$$
 b^2\det(c,L_0(c{\cal T}u))
        =\omega'{\cal T}u+2\omega\,\partial_\theta{\cal T}u .
$$
With $H={\cal T}u$, $u=(1+z\partial_z)H$, this gives
$$
  (z\partial_z-2-6\xi\partial_\xi)H
  =\frac{3 b^2}{\omega'}\det(c,L_0(d{\cal T}v))
       -\frac{6 b^2}{i\omega' z^2}(E_i-E_{-i})=:\mathcal E.           \tag{U7}
$$
Division uses only $\omega'\ne0$ in this disk. The factor $6$ multiplies the angular dilation, even though the original equation had a second angular derivative.

We give bounds that can be iterated on the *same* angular neighborhood with controlled total radius loss. Fix an integer $n\ge2$, use $0<|z|\le Z_n=\delta_0/n$ with $|\varphi|\le D_0$, and for $p\ge0$ write
$$
 \|h\|_{p,R}=\sum_{k\ge0} R^k
                   \sup_z |z|^{-p}|[\xi^k]h(z,\xi)|.
$$
Radii used below lie between fixed positive $R_0/2$ and $R_0$, where a strictly larger disk still lies in the neighborhoods of all the preceding estimates. Use sums of norms for vectors. Constants are independent of $n,p$ for $1/2\le p\le n+1/2$. Take $\delta_0>0$ sufficiently small, fixed once.

For $R'=R-R_0/(4n)$, $R''=R-2R_0/(4n)$ put
$$
       M_p(R)=\|u\|_{p,R}+n\|v\|_{p,R},\qquad P=p+1.
$$
We claim
$$
 \|v\|_{p+2,R'}\le C(1+n/P)M_p(R),\qquad
 \|\mathcal E\|_{p+1,R''}\le C(1+n/P)^2M_p(R).                       \tag{U8}
$$
We verify the estimates including the infinite Volterra tail.

The norms have the product estimate with additive weights. Multiplication by a function bounded on the larger disk, also depending on the sheet and radius of $z$, is uniformly bounded at weight zero by Cauchy estimates. An angular derivative costs $C/\Delta R$ across a radius loss $\Delta R$, by the coefficient formula and boundedness of the analytic multiplier $\omega'$. Thus $k$ derivatives cost $(C k n)^k$ between $R$ and $R'$. The $j$-fold iterated correction to $K(z,B_\lambda)$ has $j$ ordered radial integrations in $z$ and $j$ in $w$, with final argument of $f$ the innermost $z$ variable. Perform angular differentiations at fixed characteristic coordinates before substituting the endpoint for $w$. The factors $L(s,t)$ commute as operators in $\theta$ because their scalar coefficients do not depend on $\theta$ in these coordinates. Thus their product has only derivatives $\partial_\theta^{2l}$ with $0\le l\le j$ and a sum of coefficient norms at most $C^j$ also **after** the endpoint substitution. For this last assertion parametrize radial segments by fractions of $z$ and $B_\lambda$, and use the larger angular disk and $|B_\lambda/z|\le C$. The factor $(B_\lambda/z)^j$ from the Jacobian costs at most $C^j$ as well.

The normalized simplex integrals with the innermost weight are $1/(j!(p+1)\cdots(p+j))$. This follows by consecutive integration of powers on $0<t_j<\cdots<t_1<1$ in each variable. In the term from $cu$ the top derivative cancels after taking determinant with $c$, because the term with every derivative on $u$ is parallel to $c$. Each remaining term contains at most $2j-1$ derivatives on $u$.

The derivatives of $c$ have bounds $C^{k+1} k!$ on these disks by analyticity (equivalently use Cauchy in $\theta$ and then in $\xi$). The combined cost of the angular derivatives in this determinant is therefore at most $C^j j^{2j} n^{2j-1}\|u\|_{p,R}$. The part from $dv$ costs $C^j j^{2j}n^{2j}\|v\|_{p,R}$, also bounded by $C^j j^{2j}n^{2j-1}M_p(R)$. Replacing $c$ in the determinant by $P_\lambda$ adds a term with no cancellation but factor $O(z^2)$, harmless here since $n Z_n^2\le1$. All estimates are for angular norms on $R'$.

For $j\ge2$, retaining $P^2$ from the first two factors of the weighted simplex and bounding the remaining factors below by $j!/2$, use $j^{2j}/(j!)^2\le e^{2j}$. Thus the sum of the determinants of terms $j\ge2$ has bound
$$
                        C n^3 P^{-2} M_p(R)
                \quad\text{at weight }p+4.                          \tag{U9}
$$
Indeed the remaining series is geometric in $C n^2 Z_n^2$. The expansion equals the actual solution: the unsubstituted remainder after $j$ substitutions applied to the bounded $K$ on the two radial sectors has a separate estimate $C^j j^{2j}(|z|\,|w|)^j/(j!)^2$ times its supremum on a fixed larger angular disk, by the very same differentiation at fixed arguments. This tends to zero, on a disk still larger than $R_0$ if necessary by first reserving fixed angular margins. Thus no formal summation assumption enters (U9).

For $j=1$ the determinant is bounded by $C n P^{-1} M_p(R)$ at weight $p+2$. The difference from the last explicit term of (U6) has bound $C n P^{-1} M_p(R)$ at weight $p+3$. Indeed $L(s,t)-L_0$ has a factor $O(z)$ in both coefficients on these paths, and $B_\lambda/z-\lambda=O(z^2)$.

The cancellation for $cu$ still applies to those two errors. Replacing $P_\lambda$ by $c$ now costs the full $C n^2/P$ derivative bound multiplied by an extra $Z_n$ at this weight, again sufficient.

The $j=0$ determinant is $v-z^2\omega' u/(12\lambda b^2)$ plus terms bounded by $O(z^3)u+O(z^2)v$ with bounded analytic multipliers after extracting the powers. Use the exact equation with this initial $v$ isolated, the one-iterate bound and (U9). At weight $p+2$ this proves the first estimate of (U8), since $Z_n^2 n^3/P^2\le C n/P$. For the remaining errors at weight $p+3$, the term $O(z^2)v$ uses the improved first bound for $v$ at $R'$. By (U9) the tail costs $C Z_n n^3/P^2\le C n^2/P^2$ times $M_p$. Finally $L_0(d{\cal T}v)$ at radius $R''$, weight $p+1$, costs at most
$$
         C Z_n n^2 (p+3)^{-1}\|v\|_{p+2,R'} .
$$
This uses the radial average on a function of weight $p+2$ and the second radius loss. These estimates prove the second inequality in (U8).

## U3. A radial estimate exploiting the angular critical point

Use half-integers $p=1/2,3/2,\ldots,n-1/2$. At Taylor order $k$ in $\xi$, (U7) becomes
$$
           (z\partial_z-\lambda_k)H_k=\mathcal E_k,\qquad
                                      \lambda_k=2+6k .
$$
For $\lambda_k<p+1$ integrate along the ray from zero, using flatness of $H$ there. The coefficient at weight $p+1$ costs the corresponding bound for $\mathcal E_k$ divided by $p+1-\lambda_k$. For $\lambda_k>p+1$ integrate from $Z_n$ inward. The same estimate holds with denominator $\lambda_k-p-1$, plus the incoming value there with weight $Z_n^{-(p+1)}$.

Pass back to $u_k=(1+\lambda_k)H_k+\mathcal E_k$. The ratio $(1+\lambda_k)/|\lambda_k-p-1|$ is bounded by $C(p+1)$ uniformly, using the half-integer choice. For the incoming values the sum with the extra factor $1+\lambda_k$ is bounded at $R''$ by the original supremum of $H$ on the larger disk times a fixed constant, by Cauchy estimates. Their weights all use the same outer radius. Hence
$$
       \|u\|_{p+1,R''}\le C P\|\mathcal E\|_{p+1,R''}
                                    +C Z_n^{-(p+1)}.
$$
Insert (U8), also using $n Z_n$ bounded for the $v$ component. The recurrence is
$$
       M_{p+1}(R'')\le (C n^2/P)M_p(R)+ C Z_n^{-(p+1)}.              \tag{U10}
$$
Multiply by $Z_n^{p+1}$. The factor in the new recurrence is at most $C'n/P$. The initial scaled $M_{1/2}(R_0)$ is bounded by $C(1+n)$ using flatness and the reserved larger disk. Iterating $n$ times uses only $R_0/2$ of radius. Products of any last $j$ factors are bounded by $(C'n)^j/j!$. Summing gives, at radius $R_0/2$,
$$
                  M_{n+1/2}\le C_1^n Z_n^{-n-1/2}.
$$
Taking $n$ the integer part of $\delta_0/(2 C_1 |z|)$ with $C_1\ge1$ yields on the whole closed sector
$$
                       |f(z,\theta)|\le C e^{-c/|z|} .             \tag{U11}
$$
The small angular neighborhood is independent of $n$. No quantitative bound on the original Taylor asymptotic constants was used.

## U4. Single-valuedness and the material application

For fixed angle in this neighborhood set $t=-1/z$. Since $D_0>\pi/2$, each transformed component $F(t)$ is holomorphic and bounded by $C e^{-c|t|}$ in a right half-plane $\Re t>b_0$. For real $x>b_0$ the integral
$$
                 \int_{x-i\infty}^{x+i\infty}F(t)e^{\lambda t}\,dt
$$
is holomorphic for $|\Im\lambda|<c/2$, independent of $x$ by shifting vertical lines, and zero for all sufficiently small real $\lambda$ by letting $x$ tend to infinity (use $|x+iy|\ge(x+|y|)/\sqrt2$). Hence it vanishes for every real $\lambda$. Uniqueness of the Fourier transform on each line proves $F=0$.

Thus $A(z^\uparrow)=A(z)$ on the overlap, first near the chosen angle, then throughout the connected overlap and angular strip by analyticity. The axis function descends to a bounded single-valued holomorphic function on a punctured disk, removable at zero jointly in $\theta$ by the Laurent coefficients. Equation (U4) gives a holomorphic extension of the whole pair in a smaller bidisk, by iteration from $A(z)+A(w)$ with fixed angular margins. Indeed the same $C^j j^{2j}/(j!)^2$ estimate times $|zw|^j$ proves convergence and equality with the original solution. In geometric coordinates, substitute $a=u v$ and divide the first nondegenerate component by $u^2$. The resulting analytic function has leading term $2c_j(\theta)v$ at $u=0$, so its unique small root is analytic in $u,\theta$. Both actual zero arms must be that same graph.

For a legal match the common total in $E$ is $Z$, by Rellich and the two boundary traces. In the physical sector of $G_A$ near the crossing it coincides with the continued field on the fluid side by interior uniqueness. Indeed each transverse circle of sufficiently small radius meets the smooth full graph in two points near its two opposite tangent rays. The fluid arc connects the common sector to the negative arm without leaving the range (U1) on the short marks. Thus the trace on the buried graph is zero. The same argument applies to the reflection, which also follows from the symmetry of $Y$. This verifies the physical implication.

For the five-jet comment, $(z^2+w^2)/2=2ua$ is the even leading quadratic. At degree three the equation gives a harmonic, even term and the trace on the ray $a=0$ is zero since $H_+=O(u^3)$. Thus its only possible multiple of $z^3+w^3$ vanishes. At degree four the equation fixes the displayed mixed term and leaves an even harmonic multiple of $z^4+w^4$. On $a=0$ the mixed term vanishes and $z^4+w^4=-2u^4$. The leading quadratic evaluated at $a=H_+$ contributes $2c u^4/(4b^2)$, yielding (U2) with $\beta=1/(4b^2)$. This calculation only uses the assumed power asymptotics, and makes no deduction about the existence of sectorial continuation from a finite jet.


Use AGENTS.md to verify the above proof for the statement.