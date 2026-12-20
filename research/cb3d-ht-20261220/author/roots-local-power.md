# A necessary local amplification with no upper bound on the radius

## 1. The physical quantifiers and the conclusion

Fix $k>0$, $|d|=1$, the sole plane $p=e^{ikd\cdot x}$ with coefficient exactly one, and the original legal smooth sound-soft materials. Each has connected material, connected embedded one-sided compact complete wall, connected own exterior, zero trace of its own Helmholtz total and a three-dimensional Sommerfeld scattered wave. Use the half-turn setting of [polar.md](polar.md). The two materials are positive smooth radial graphs about the same point on the incident axis, exchanged by the half-turn $\mathscr R$ about this axis. Zero is a regular value of the difference of radii. Assume equality of the **complete complex** far fields.

In the following proof use the dimensionless coordinates, rotation and constant phase removal of that note, so $p=e^{iz}$, $d=e_3$, $x=(X,z)$, $r=|x|$ and $\omega=x/r$. Write $a,b$ for the radii of $A,B$ respectively, $W=\max |a-b|$ and $\epsilon=1-\pi^2/W^2$. We use (P2)–(P4), the latter in particular implying $\epsilon>0$ at a match. There are numerical $c,\epsilon_0>0$ such that if $0<\epsilon<\epsilon_0$ then
\[
            \boxed{\displaystyle
             \sup_x\left(\int_{B_1(x)\cap G_A}|U_A|^2\,dx'\right)^{1/2}
                             \ge c\,\epsilon^{-1/50}.}              \tag{L1}
\]
The variable of integration is $x'$, with $U_A=U_A(x')$. In original variables replace the ball radius by $1/k$, multiply the integral by $k^3$, and use $W=k W_{\rm phys}$. The same estimate holds on $B$ by symmetry.

In particular increasing the entire radius, the number of patches or the total radiated power arbitrarily cannot by itself allow matching along a sequence of gaps approaching $\pi$ if the unit-scale energy of the genuine fields stays bounded. This is a necessary condition on the true totals, not a uniform gap independent of their local amplitudes. There is no restriction on the global radius even of the form $\exp(\exp(\epsilon^{-C}))$.

Several ideas in the proof start from [aperture.md](aperture.md): choosing a superlevel set by angular energy, extracting the upper conormal with a quotient test, and locking the two labels on squares. The logarithmic housing hypothesis of that argument is unavailable here. To avoid a distant-source loss, we use a support selected by the physical function $-z-|X|$, and an outgoing Fourier calculation on localized tests. We first rule out an oblique support by testing the vertical momentum against the true conormal. Only then is the support usable for radial propagation. At each occurrence the local mass, and not the global scattering charge, pays for the discarded error.

## 2. Local bounds, pressure and choice of support

Suppose along a sequence of matches
\[
           R=1/\epsilon\to\infty,\qquad
           \sup_x\|U_A\|_{L^2(B_1(x)\cap G_A)}\le R^{.02}.
\]
Decimal exponents are exact rational numbers throughout. Write $M=R^{.02}$. Numerical constants or constants depending only on fixed test profiles do not depend on any housing radius. Write $O=A\cup B$, $Q=B\setminus\bar A$, $b_*=\max(a,b)$, $a_*=\min(a,b)$. Set $w_1=U_A|_Q$ extended by zero, $w_2=w_1\circ\mathscr R$ and $w^\#=w_1+w_2$. There is at most one occupied interval on a ray for the sum, of length $\le W\le4$. The labels have disjoint supports up to null sets. The physical common exterior total extended by zero in $O$ is $Z$. Let $V=Z-e^{iz}$ and $\beta=(\Delta+1)Z$. In particular $V=-p$ throughout $O$. The common exterior is connected by radial paths and the exposed upper traces of the rooms match the true exterior conormals by continuation of the actual smooth own solutions. We use
\[
 \begin{split}
       V&=-G*\beta,\qquad G(x)=e^{i|x|}/(4\pi |x|),\\
       \int\varphi\,d|\beta|
         &\le C\int|w^\#|[(\Delta+1)\varphi]_+,\\
       \int\varphi\,d|\beta|
         &\le C\int(|w^\#|\varphi+|\nabla w^\#|\,|\nabla\varphi|),
                              \qquad \varphi\ge0 .                 \tag{L2}
 \end{split}
\]
These are (230): the outgoing fundamental solution and the absolute-value inequalities for the zero-trace real and imaginary projections on the rooms. For example their regularized absolute values satisfy the nonnegative Helmholtz inequality in the room in the limit. The zero extension contributes the absolute conormal on each face. Dropping the lower faces gives the bounds. Tubes about the seams vanish at fixed geometry by smoothness of the own fields. The second inequality extends to nonnegative compactly supported $H^1$ tests by traces at fixed geometry.

The total on either original exterior has the unit-ball bound by half-turn symmetry. On the own exterior, $e^s U_A$ is harmonic with an extra real variable $s$. Its squared modulus extended by zero across the zero wall is subharmonic by a zero-trace test. Apply the ball mean inequality, and do the same for $B$. This gives
\[
   \|V\|_\infty+\|w^\#\|_\infty+
               \sup_x|\beta|(B_1(x))\le C M ,                     \tag{L3}
\]
using the first positive-part test of (L2) on a unit cutoff for the last bound. We never sum (L3) over the whole housing without a decaying kernel.

### 2.1. The angular selection

At a radius $s\ge c_0R$ with $c_0>0$ a small fixed constant, call $(s,\theta)$ eligible if
\[
        \{b_*\ge s\}\cap\{s|\omega-\theta|\le R^{.49}\}
\]
supports a nonzero $H^1$ function on the sphere with Rayleigh quotient $\le R^{-.94}$ in the metric $s^2\,d\omega^2$ of the sphere of radius $s$. Support here means vanishing almost everywhere off the indicated set. There is an eligible pair with $s\ge 10 c_0R$ and $|\theta+e_3|\le C R^{-.5}$. Indeed (P2) gives a fixed fraction of $N=\int_Q r|w_1|^2$ in this cap at radii $\ge cR$, up to numerical cap enlargement. Use dyadic scales supported in $s\le r\le4s$ and a bounded overlap covering by physical disks of radius $R^{.49}$ at scale $s$, with squares of cutoffs summing to at least a fixed positive constant. Use a slightly larger cap taper of spherical derivative $O(\sqrt R)$. For each product cutoff $\zeta$ take the angular function $\|\zeta r^{3/2}w_1\|_{L^2(dr)}$. Its support has the required superlevel property. The sum of the squared norms in $d\omega$ is at least $cN$, and the analogous sum of squared angular derivatives divided by $s^2$ is at most $C(D+R^{-.98}N+R^{-1}N)$, where $D=\int r|\nabla_\omega w_1|^2 dr\,d\omega\le C R^{-1} N$ by (P4). The derivative of a Hilbert norm is bounded by the norm of the derivative. This proves the assertion by selection, since the area factor $s^2$ cancels in each quotient.

Define
\[
          P(x)=-z-|X|,\qquad p_*(\omega)=-\omega_3-|\omega_\perp|.
\]
Choose an eligible pair $(S,\omega_0)$ maximizing $s p_*(\theta)$, and let $P_*=S p_*(\omega_0)$. The maximum exists at each fixed geometry: $s$ is bounded by the physical maximum radius, normalized witnesses have bounded $H^1$ norm at fixed geometry, and strong $L^2$ compactness and weak lower semicontinuity preserve eligibility on the closed limiting support. By the first selection,
\[
       S\ge P_*\ge 5c_0R,\qquad -(\omega_0)_3>|\omega_{0,\perp}|.
                                                                  \tag{L4}
\]
The last inequality alone does not give a useful uniform lower bound on $p_*(\omega_0)$. Such a bound will follow from the actual incident loading.

### 2.2. Suppression beyond the support

For every fixed $c>0$, uniformly at points $y$ with $P(y)-P_*\ge c\sqrt R$, we have
\[
 \|w^\#\|_{H^1(B_2(y))}+|\beta|(B_1(y))
             \le C M(1+D_y)^C
                 \exp[-c' D_y R^{-.48}\log R],\qquad D_y=P(y)-P_* .
                                                                  \tag{L5}
\]
The ball radii can be increased by fixed constants. The growing exponential decay in $D_y$ is significant for a housing of unbounded size.

To prove this, every radial slice through a ball of radius $2R^{.48}$ centered at a point with score at least $P_*+D_y/2$ is ineligible at its radius with disk center in the direction of the ball center. Indeed the disk at that radius covers the slice and a change of radius $O(R^{.48})$ leaves the score strictly higher than $P_*$. The minimum eligible radius is respected by (L4). For $U=r w^\#$ and any cutoff $\zeta$ in this ball the weak equation gives
\[
    \int\big[|(\zeta U)_r|^2-\lambda_0|\zeta U|^2+
                     r^{-2}|\nabla_\omega(\zeta U)|^2\big]
       =\int (R^{-1}\zeta^2+|\nabla\zeta|^2)|U|^2,\qquad
                      \lambda_0=\pi^2/W^2,                        \tag{L6}
\]
where the measure is $dr\,d\omega$ and $|\nabla\zeta|$ uses physical length. The radial difference integrates nonnegatively by the Dirichlet interval inequality. The angular term is at least $R^{-.94}\int|\zeta U|^2$ by ineligibility. A cutoff one on the ball of radius $R^{.48}$ gives contraction by $C R^{-.02}$ of the squared $L^2(dx)$ mass from the doubled ball. For the interior mass in a ball about $y$ of radius at least $R^{.48}$, cover by these smaller balls with bounded overlap of the doubled balls. This gives the same contraction up to a constant from the ball enlarged by $3R^{.48}$. Iterate for $\lfloor c''D_y R^{-.48}\rfloor$ steps with $c''$ small, as $P$ is Lipschitz. The last ball uses (L3) and polynomial volume in $1+D_y$. The derivative follows by a squared unit-cutoff energy test, and pressure by (L2). This proves (L5). In particular if along fixed directions $P(r\omega)-P_*\ge c(\sqrt R+r-r_0)$ for $r\ge r_0$, its entire upper tail over a fixed physical angular disk at $r_0\ge c_0R$ costs $O(R^{-n})$ for every fixed $n$. The widening factor at radius $r$ is at most a polynomial in $1+r-r_0$.

### 2.3. A disk inside the superlevel set up to small area

Put $D_0=R^{.40}$. In the metric at $S$, a disk of radius $c D_0$ within distance $2R^{.49}$ of $\omega_0$ misses $\{b_*\ge S\}$ on a fraction $O(R^{-n})$ for every fixed $n$. To see this cover the winning disk by squares of side $D_0$ in a comparable conformal chart, with bounded overlap. A square of positive mass has quotient $\le C R^{-.94}$. After scaling it to unit size and normalizing, the witness has gradient norm at most $C R^{-.07}$ and mean of modulus at least $1/2$. The $L^p$ norm of the deviation from the mean is at most $C_p R^{-.07}$ for each finite $p\ge2$. For instance integrate the gradient along segments to all other points in the square and use Young's inequality with the truncated $|x|^{-1}$ kernel. Taking $p$ sufficiently large for each $n$ proves the fraction estimate on an inscribed disk.

Take $x_0$ on this central ray at radius $S-C D_0$ with a fixed adequate $C$. A ball of radius $c'D_0$ there with $c'$ small lies in $O$ up to a volume fraction $O(R^{-n})$ for every fixed $n$, by polar integration. This allows a test of the full incident wave in the next section. No regular cap of a stipulated radius has been assumed on the wall.

## 3. Removing the remote sources without their total variation

The following observation is used twice. Let a smooth test be supported in a ball about $x_c$ of radius $C R^b$ and have the form
\[
             f(x_c+Y)=e^{i a\cdot Y}F(Y),\qquad |a|=1,\qquad
    |\partial^\alpha F|\le C_\alpha R^{C_1-\kappa|\alpha|}
                                                                  \tag{L7}
\]
with $\kappa>0$, $C_1$ fixed and $b>0$. Suppose there are fixed $c>0$ and $d_1\ge .50$, $d_1>b$, such that
\[
     P(x_c+Y)-P_*\ge c(R^{d_1}+|Y|)
       \quad\text{if } |Y|\le c R^{d_1}
       \quad\text{or } |Y/|Y|-a|\le c .                            \tag{L8}
\]
Then with the bilinear convention,
\[
                           \int V f=O_n(R^{-n})                    \tag{L9}
\]
for every $n$.

First multiply the Fourier transform in the $Y$ coordinates by a fixed smooth cutoff to a sufficiently small ball around $a$, equal to one near $a$. The discarded inverse transform has $L^1$ norm $O_n(R^{-n})$: integration by parts in the transform of $F$ uses $R^{-\kappa}$ per derivative and costs polynomial factors for its support and for any fixed number of frequency derivatives. Apply the same estimate to frequency derivatives through order four on the discarded region and use Fourier inversion with polynomial weights. Equation (L3) permits this replacement independently of the housing. Denote the retained test by $f_0$.

By (L2) its pairing equals $-\int(G*f_0)(y)\,d\beta(y)$. The outgoing kernel centered at $x_c$ can be written, with Fourier convention $\widehat f(\xi)=\int e^{-iY\cdot\xi}f(Y)\,dY$, as the limit
\[
 \frac{i}{(2\pi)^3}\int_0^\infty e^{-\delta t}
          \int e^{iY\cdot\xi+i t(1-|\xi|^2)}
                      \widehat{f_0(x_c+\cdot)}(\xi)\,d\xi\,dt ,
                   \qquad \delta\downarrow0.
\]
Indeed the integrated multiplier is $(|\xi|^2-1-i\delta)^{-1}$, whose decaying fundamental solution is $e^{i\sqrt{1+i\delta}|Y|}/(4\pi|Y|)$ by the radial equation and its unit flux singularity. Dominated convergence in the convolution at fixed geometry gives $G*f_0$.

Outside the cone in (L8) the frequency gradient $Y-2t\xi$ has modulus at least $c'(|Y|+t)$ on the support, by taking the cutoff small enough. Each frequency integration by parts on $|Y|\ge c R^{d_1}$ gains $C R^b/(|Y|+t)$ at the expense of fixed-order constants: frequency derivatives of the amplitude cost $R^b$ per derivative by the spatial support before filtering, and derivatives of the integration vector field are $O_j((|Y|+t)^{-1})$. After integrating in $t$ the bound is $C_j R^{C_2+b j}|Y|^{1-j}$, with $C_2$ independent of $j$. Integration against the unit-ball pressure bound costs only a power of $|Y|$ in each dyadic shell, so $d_1>b$ proves any required inverse power. In the remaining region (L8) gives (L5) with a gap growing linearly in $R^{d_1}+|Y|$. Here the absolute convolution is bounded by a fixed polynomial in $R$ using the $L^1$ and supremum bounds on $f_0$. A unit-ball cover and exponential summation give (L9). In particular outgoing waves from the entire interior of a very large body have been removed by their exact propagation direction, not by bounding the full pressure measure.

## 4. Vertical test and conormal extraction

Take a nonnegative smooth transverse cutoff $\chi(X)$ centered at the transverse coordinate of $x_0$, a fixed rescaled bump of integral $c_\chi D_0^2>0$ supported in a disk of radius $c''D_0$. Let $t=-z$. Use a real smooth product cutoff $\Psi(x)=\chi(X)H(t)$, with $H$ rising from zero to one on a fixed rescaled interval of length $c'' D_0$ about $t_0=-(x_0)_3$, then falling to zero on its translate by $10\sqrt R$. The rescaled profiles are fixed. The lower transition lies inside the ball of §2.3 by choosing $c''$ small. The upper derivative test $e^{it}\chi(X)H'_+(t)$, where the subscript denotes the falling transition, obeys (L7)–(L8) with $a=-e_3$, $b=.40$ and $d_1=.50$. In fact $P(x_0)\ge P_*-C R^{.49}$, and on adding a vector in a fixed small cone about $-e_3$, $P$ increases by at least half the vector's length.

Pair $(\Delta+1)V=\beta$ with $e^{it}\Psi$. The terms in $(\Delta+1)(e^{it}\Psi)$ are $e^{it}\chi(H''+2iH')$ and $e^{it}H\Delta_X\chi$. After division by $D_0^2$ the second derivative errors cost at most $C M(D_0^{-1}+\sqrt R/D_0^2)=o(1)$. The upper first derivative costs $O_n(R^{-n})$ by (L9). On the lower transition $V=-e^{-it}$ except for the negligible fraction in §2.3, controlled by (L3). Hence
\[
                  \frac1R\int e^{-iz}\Psi\,d\beta
                       =(-2i c_\chi+o(1))\,D_0^2/R .              \tag{L10}
\]
In particular the modulus is bounded below by $c R^{-.20}$.

### 4.1. Room estimates in local coordinates

Use $dQ=S^2\,d\omega/R$, $\nabla_Q=(\sqrt R/S)\nabla_\omega$ for angular area and gradient; the symbol $dQ$ here denotes scaled spherical area and not volume in the room $Q$. Fixed disks in this metric have physical size $C\sqrt R$ at radius $S$. Let $T=R^{.53}$. For each label or the sum $v$, on any such fixed disk and for whole occupied intervals meeting $|r-S|\le C T$, one has
\[
 \begin{split}
  &\int\!\!\int(|v|^2+|v_r|^2+|\nabla_Q v|^2)\,dr\,dQ\le C M^2,\\
  &e_v(\omega)^2=\int_{\rm interval}(|v_r|^2-\lambda_0 |v|^2)\,dr
            \ge0,\qquad \|e_v\|_{L^2(dQ)}\le C R^{-1/2} M .         \tag{L11}
 \end{split}
\]
One may use any fixed enlargement of the disk and $C$ in these statements. For the mass alone use (L3) and radial length four, also on enlarged cutoffs. For the derivatives use (L6) for $r v$ with a cutoff supported on a fixed enlargement and identically one on the contributing intervals. It costs $O(R^{-1/2})$ in physical first derivatives. The radial deficit and angular energy are separately nonnegative after integration. Divide by $S^2$ and use $r\asymp S$. To convert the deficit to that of $v$, on each whole interval $\int|(rv)_r|^2=\int r^2|v_r|^2$ by the zero endpoints. The variation of $r^2$ costs $O(S)$ times the radial mass and derivative energy before dividing by the squared end radius. Since $S\ge cR$ this is allowed. This also proves the estimates with $M$ on the right replaced by the $L^2(dr\,dQ)$ norm of $v$ on a fixed enlargement of the cutoff, as long as the entire selected intervals are covered. The restriction to $|r-S|\le C T$ will be removed at the upper end only where (L5) is available.

On a ray of occupied length $h=b_*-a_*$ at least $\pi/2$, the radial projection of $w^\#$ onto $A\sin(\pi(r-a_*)/h)$ has error $\le C e_{w^\#}$ in $H^1(dr)$ by the second Dirichlet eigenvalue. Also $(W-h)\|w^\#\|_{L^2(dr)}^2\le C e_{w^\#}^2$ and $W-\pi=O(R^{-1})$. On shorter intervals the entire $H^1(dr)$ norm is $O(e_{w^\#})$. These estimates do not select one spatial eigenmode of the whole room.

### 4.2. The vertical conormal

For $|\alpha|\le1$ put
\[
                 J(\alpha)=\int_{-\pi}^0 \sin(-s)e^{-i\alpha s}\,ds,
               \qquad C_*(\alpha)=-1/J(\alpha).
\]
This denominator is bounded below in modulus: after a central phase shift the cosine factor is positive in the open interval for $|\alpha|\le1$. The function and its first derivative are bounded. We claim
\[
       \frac1R\int e^{-iz}\Psi\,d\beta
        =\int C_*(\omega_3)e^{-ir\omega_3}\Psi(r\omega)
                              w^\#(r\omega)\,dr\,dQ
                         +O(M R^{-1/4}).                           \tag{L12}
\]
All contributing rays are in a fixed scaled disk around $\omega_0$, and their intervals lie in $|r-S|\le C\sqrt R$ if they meet the support. Here is the extraction, including how to test on the upper graph without slope bounds.

Take a radial cutoff equal to one throughout those intervals and supported in $|r-S|\le C'\sqrt R$, with first derivative bounded by $C/\sqrt R$. Put $H_1$ equal to this cutoff times $w^\#/M$, $a_1=\|H_1\|_{L^2(dr)}$, $\tau=R^{-1/4}$ and $c_W=\pi/(2\sqrt{2W})$. Use
\[
 f=\frac{c_W\int_0^r |H_1(t,\omega)|\,dt}{\tau+a_1},\qquad
 \ell_1=1-\frac{c_W\int_0^\infty|H_1(t,\omega)|\,dt}{\tau+a_1}.
\]
It has endpoint values $0,1-\ell_1$ and satisfies
\[
 |f|+|\ell_1|+\|f_r\|_{L^2(dr)}\le C,\qquad
 |\nabla_Q f|+|\nabla_Q\ell_1|
              \le C\tau^{-1}\|\nabla_Q H_1\|_{L^2(dr)} .
\]
The bound follows by differentiating the quotients and using support length four, including for angular weak derivatives almost everywhere. The products with the cutoffs are legitimate $H^1$ tests. Traces at fixed geometry agree with the radial values by the continuous zero extensions or by the radial absolutely continuous representatives on the smooth graph faces. The radial estimates after (L11) give $|\ell_1|a_1\le C(\tau+e_{w^\#}/M)$ on contributing intervals by comparison with the first sine of length $W$, since $c_W$ is its $L^2/L^1$ ratio. Thus (L2) with $\Psi|\ell_1|$ and the derivative estimates give
\[
       R^{-1}\int\Psi|\ell_1|\,d|\beta|
          \le CM(\tau+R^{-1/2}+D_0^{-1}+R^{-1/2}\tau^{-1}).
\]
Indeed $dx/R=(r/S)^2dr\,dQ$, $\Psi$ costs $C/D_0$ per physical first derivative and the physical angular derivative of $\ell_1$ costs $C R^{-1/2}$ times its scaled norm. Radial lengths in the room are at most four. No derivative of the rapid phase is needed for this absolute error.

Pair $-(\Delta+1)w^\#$ with $R^{-1}e^{-iz}\Psi f$ bilinearly. This gives the left side of (L12) up to the last error by the zero lower endpoint and upper conormal identity. The angular derivative pairing costs at most $CM(R^{-1/2}+R^{-1}\tau^{-1})$ by (L11), since the physical angular phase derivative is bounded by one. The radial part, after replacing $(r/S)^2$ by one at cost $CM\sqrt R/S$, uses $w_r^\#(e^{-iz}\Psi f)_r-w^\#e^{-iz}\Psi f$. With $f$ fixed, replace $w^\#$ by the first sine on long intervals and zero on short ones. The error is bounded by $C\int e_{w^\#}\,dQ$ on the disk by the radial norm bounds. Integration by parts on a long interval gives the upper term $-(\pi/h)A e^{-ib_*\omega_3}\Psi(b_*\omega)(1-\ell_1)$ plus an error bounded by $C|\pi^2/h^2-1||A|$. Dropping $\ell_1$ and using the first-sine comparison cost at most $C M(\tau+R^{-1/2})$ after integration. At $h=\pi$ the upper term without $\ell_1$ is exactly the radial integral on the right of (L12) with the sine and the cutoff frozen at the endpoint. Unfreezing costs $CM/D_0$. Varying $h$ costs $C(e_{w^\#}+R^{-1}\|w^\#\|_{L^2(dr)})$ per ray by Lipschitz dependence and the deficit. This proves (L12).

### 4.3. The support is close to the backward pole

Write $\sigma_0=|\omega_{0,\perp}|$. If $\sigma_0\ge R^{-.12}$ then $\sigma=|\omega_\perp|\ge\sigma_0/2$ throughout the disk supporting (L12). Integrate by parts on the sphere at fixed $r$ using $\nabla_\omega\omega_3/\sigma^2$ on this disk. Its length is $\sigma^{-1}$ and its divergence is bounded by $C/\sigma^2$. The zero extension of $w^\#$ permits the integration by parts without any moving angular endpoint terms. By (L11) and the support length, the right-hand integral in (L12) is bounded by
\[
         C M\big((\sigma_0 D_0)^{-1}
                    +(\sigma_0\sqrt R)^{-1}+(S\sigma_0^2)^{-1}\big).
\]
Here the derivative of $C_*$ costs at most a constant on the sphere. The result plus $O(MR^{-1/4})$ is $o(R^{-.20})$, contradicting (L10). Therefore
\[
          \sigma_0<R^{-.12},\qquad
          |\,\omega_0+e_3\,|\le 2 R^{-.12},\qquad
          p_*(\omega_0)=1-o(1).                                   \tag{L13}
\]
The sign at the pole follows from (L4). In particular the vertical tube of (L10), when projected angularly to radius $S$, now has area at most $C D_0^2$. Indeed its transverse radius costs $O(D_0)$ and the length $O(\sqrt R)$ along $-e_3$ moves its angular projection by at most $C\sqrt R(R^{-.12}+R^{.49}/S)=o(D_0)$ in that metric. Its center is within $O(R^{.49})$ of the winning center. This sharper area estimate will be used only in the final contradiction.

## 5. A radial transfer identity independent of the housing

Consider fixed-size angular disks in the scaled metric, centered on or within a fixed scaled distance of the short arc from $\omega_0$ toward $-e_3$, stopped after physical length $100T$ at $S$ if necessary. All estimates hold on any fixed enlargement. The spherical metric is uniformly comparable with a flat metric on these disks. In particular the stereographic metric rescaled to have factor one at the pole has factor $1+o(1)$ uniformly there by (L13). Along the central arc $p_*$ increases, so throughout any fixed enlargement
\[
            S p_*(\omega)\ge P_*-C\sqrt R,\qquad
                        p_*(\omega)=1-o(1).                        \tag{L14}
\]
By (L5), all tails $r\ge S+cT$ of the room and of the pressure on these disks are $O_n(R^{-n})$ with any fixed $c>0$. To check this when the physical disk widens at high $r$, divide into unit radial slabs. Their physical volumes and unit-ball covering numbers are at most $C R(1+(r-S)/S)^2$ up to a fixed enlargement. The score gap is at least $c'(r-S)$ there. The sum beats every power also after any fixed polynomial weight in $r/S$. Thus no global volume multiplier is required.

For any fixed positive integer $j$ take a smooth cutoff $0\le\theta_j(r)\le1$, zero for $r\le S-(j+1)T$, one for $r\ge S-jT$ and derivative bounded by $C/T$. Define
\[
          m_j=\|\theta_j w^\#\|_{L^2(dr)},\qquad
          P_j=\pi^{-1}\int e^{ir}\theta_j(r) w^\#\,dr .
\]
Use superscripts $(1),(2)$ for label versions of $m_j$. Only boundedly many fixed indices will be used, so all implied constants can be uniform in them. Define an angular illumination
\[
             I_j(\omega)=\int \eta_j(r)
                      e^{ir(1+\omega_3)}\,dr,
\]
where $\eta_j$ is a smooth nonnegative bump of integral one and width $D_0$ about $S-(j+3)T$, obtained by rescaling a fixed profile. For a fixed-disk supported $g\in H^1_Q$ such that $g=0$ almost everywhere on $b_*<S-(j+1)T$ we claim
\[
            \left|\int g(P_{j+2}-I_j)\,dQ\right|
                    \le C M R^{-.22}\|g\|_{H^1_Q}.                 \tag{L15}
\]
Here $H^1_Q$ denotes the norm in $dQ$ and $\nabla_Q$.

### 5.1. Exact outward test

Normalize the norm of $g$ to one. Take $H(r)$ zero to the left, rising to one with derivative $\eta_j$, and returning to zero using the same profile at $S+3T$. Use the test
\[
                  R^{-1}(S/r)e^{ir}H(r)\,g_s(\omega)
\]
against $(\Delta+1)V=\beta$. Here $g_s$ is a smoothing of $g$ on scaled length $R^{-.225}$ in a local conformal chart, extended by zero outside a fixed enlargement. The usual convolution bounds give
\[
  \|g-g_s\|_2\le C R^{-.225},\quad
  \|g_s\|_{H^1_Q}\le C,\quad
  \|\Delta_Q g_s\|_2\le C R^{.225}.
\]
In physical tangential lengths at $r\asymp S$ the derivatives of order $n$ of $g_s$ are bounded by $C_n R^{.225-.275 n}$, using the two-dimensional kernel $L^2$ norm for the supremum. Differentiation of the smooth rescaled charts adds no larger terms.

The exact Helmholtz residual inside the pairing is
\[
       R^{-1}(S/r)e^{ir}\big[(H''+2iH')g_s
                                      +r^{-2}H\Delta_\omega g_s\big].
\]
The integrated second-derivative costs are bounded by
\[
          C M\big(D_0^{-1}+ T R^{-1}R^{.225}\big)
                        \le C M R^{-.245}.
\]
This uses (L3) and $\Delta_\omega=S^2\Delta_Q/R$. For the falling part of $H'$ apply (L9) with center $(S+3T)\theta$ at the disk center direction $\theta$, $a=\theta$, $b=.50$, $d_1=.53$. The support is within $C\sqrt R$. The phase after removal of the linear oscillation has first derivative $O(\sqrt R/S)$ there, and higher $(n\ge2)$ derivatives $O_n(S^{1-n})$. The other factors have (L7) by the displayed smoothing bounds, with $\kappa=.275$ or smaller. By (L14) the center has score excess at least $2T$ for large $R$, and adding a vector in a fixed small cone about $\theta$ increases $P$ by a fixed fraction of its length since $\theta$ is close to $-e_3$. Hence (L8) holds. This is the only use of the radiation condition in dropping the upper transition, apart from the physical representation itself.

For the rising part return to $g$ at cost $CM R^{-.225}$ by (L3). Now $V=-p$ on the contributing angles throughout this transition by its radial placement. The factor $r/S$ in the resulting integral can be replaced by one with error $C T/S$. To return to $g$ in the pressure pairing use (L2) with $H |g-g_s|$ and the radial factor $S/r$. From (L11) the error after the $1/R$ normalization is at most
\[
            C M\left(\|g-g_s\|_2+R^{-1/2}
                                    \|\nabla_Q(g-g_s)\|_2\right).
\]
Indeed the angular physical derivative costs $O(R^{-1/2})$ and the radial length of the occupied interval is at most four. Removing $S/r$ there costs $CM T/S$ by the same estimate. Thus
\[
               R^{-1}\int H e^{ir}g\,d\beta
                       = -2i\int g I_j\,dQ + O(M R^{-.225}).       \tag{L16}
\]
This calculation permits spill of $g_s$ onto angles outside the support condition. The replacement before using the interior trace is essential.

### 5.2. Radial conormal and the sign

As in §4.2, take $H_1=w^\#/M$ with a radial cutoff one on a margin of four about the support of $H$, supported on a fixed enlargement at scale $T$. Use the same $a_1,\tau,c_W$, now replacing $\tau$ in the denominators of $f,\ell_1$ by $\tau(1+|g|)$. The first bounds on $f,\ell_1,f_r$ remain, and
\[
     |g|(|\nabla_Q f|+|\nabla_Q\ell_1|)
       \le C(\tau^{-1}\|\nabla_Q H_1\|_{L^2(dr)}+|\nabla_Q g|).
\]
This follows by direct weak differentiation using $|g|/(\tau(1+|g|)+a_1)\le\tau^{-1}$. It justifies the products as $H^1$ tests by truncation. Angular identities hold almost everywhere, sufficient on the graph faces since their pressure projections are absolutely continuous in the angle at fixed geometry. The endpoint error uses
\[
              |\ell_1|a_1\le C(\tau(1+|g|)+e_{w^\#}/M)
\]
on the contributing intervals, so the term with $|g|(1+|g|)$ is integrable. The estimate from (L2) with $H |g||\ell_1|$ is $C M R^{-1/4}$ after division by $R$ as in §4.2, with the additional gradient of $g$ costing $C M R^{-1/2}$.

Pair $-(\Delta+1)w^\#$ with $R^{-1}H e^{ir}g f$. For $g\ne0$ and $b_*\le S+T$, the cutoff $H$ is one throughout the occupied interval by its placement. The same is true of $\theta_{j+2}$. If $b_*>S+T$ the whole interval is negligible by (L14), also after the $H^1_Q$ test by (L2) and (L5). The angular derivative errors are $\le C M R^{-1}\tau^{-1}$ and replacing $(r/S)^2$ costs $C M T/S$. The radial calculation in §4.2 now uses
\[
                   -e^{i(a_*+\pi)}
                       =-\frac{2i}{\pi}\int_0^\pi
                                      e^{i(a_*+s)}\sin s\,ds .
\]
The deficit error costs $C\|g\|_2(\|e_{w^\#}\|_2+R^{-1}M)$ on the disk. We obtain
\[
                R^{-1}\int H e^{ir}g\,d\beta
                         =-2i\int g P_{j+2}\,dQ+O(M R^{-1/4}).
\]
This and (L16) imply (L15) by homogeneity. The sign uses the upper-room conormal pointing into the actual common exterior.

### 5.3. Local radial norms

On the disks just described,
\[
 \begin{split}
  &\|m_j\|_{H^1_Q}+\|P_j\|_{H^1_Q}\le C M,\\
  &\left\|\,|P_j|-m_j/\sqrt{2\pi}\,\right\|_2
                +\|P_j-\theta_j(b_*)P_{j+2}\|_2
                                      \le C M R^{-1/2}.            \tag{L17}
 \end{split}
\]
Use (L11), (L14) and the radial sine comparison. For $h=\pi$ the absolute ratio of the integral against $e^{ir}/\pi$ to the radial $L^2$ norm of the sine is $1/\sqrt{2\pi}$. The variation in $h$ has the deficit bound in §4.2, and freezing $\theta_j$ on one interval costs $O(T^{-1})$. This also explains the second approximation since $\theta_{j+2}=1$ wherever the interval contributes to $m_j$. The angular derivative estimates for the radial norm and integral follow by differentiating under the integral in the weak sense, and use support length four for the integral and its weak derivatives. The first estimate for $m_j$ applies to the labels separately.

Here is a local improvement used below. If the $L^2_Q$ norms of $m_i$ on fixed enlargements are bounded by constants, or tend uniformly to zero, for $i$ through a fixed number of larger indices than $j$, then the same assertion holds on the testing disk for the $H^1_Q$ norms in (L17) and for $\|m_j\|_\infty+\|P_j\|_\infty$, also for the corresponding label norms. For the derivatives use the localized version of (L11) with enlarged index; upper tails use (L14). For the supremum, the equation for $r v$ tested radially with $\theta_j^2\overline{r v}$ gives in angular distributions
\[
         -\tfrac12\Delta_Q m_j^2
        \le \frac R{S^2}\int
             (R^{-1}\theta_j^2+|\theta_j'|^2)r^2|v|^2\,dr .
\]
Indeed the radial interval inequality applied to $\theta_j r v$ discards its nonnegative deficit, and the angular energy has the favorable sign. The same formula holds for a label. On a fixed larger disk the right side in $L^2_Q$ costs at most a constant times the squared $H^1_Q$ norm of $m_{j+2}$ there plus $O_n(R^{-n})$, by $R/T^2\le1$, $H^1$ to $L^4$ and (L14) for the tail with $r/S>2$. For that tail one can first bound the $H^1_Q$ norm of the radial norm with weight $r/S$ using the summable version of (L5). In planar conformal coordinates subtract the logarithmic potential for the cut-off right side of the $-\Delta$ inequality. It is bounded by a constant times the $L^2$ norm of the source by local square integrability of the logarithm. The subharmonic mean inequality for the remainder gives the asserted bound. Finally $|P_j|\le C m_j$ by the length restriction.

## 6. Locking the radial labels

The argument is on the disk family of §5. We can use any fixed enlargements when deriving the estimates there. In particular the number of nested cutoff margins needed below is bounded independently of $R$. Let $\zeta$ be a smooth nonnegative taper, one on a testing disk and supported on a fixed enlargement, with bounded scaled derivative. The test $g=\zeta^2\overline{P_j}$ satisfies the support condition of (L15). By (L17) and $0\le\theta_j\le1$,
\[
        \Re\int\zeta^2\overline{P_j}P_{j+2}\,dQ
             \ge \|\zeta P_j\|_2^2-C M^2 R^{-1/2}.
\]
The error from (L15) is $O(M^2 R^{-.22})=o(1)$. Since $|I_j|\le1$, absorbing half the leading square gives a uniform constant bound on the $L^2_Q$ norms of $P_j$ and $m_j$ on the testing disk. This is valid for every fixed index. The improvement of §5.3 gives uniform constant bounds in $H^1_Q$ and in supremum norm, including the labels.

If $\sigma_0\ge R^{-.43}$, on the whole arc and the disks used here $\sigma\ge\sigma_0/2$, since $T/S=O(R^{-.47})$. In the last test, at each radius in $I_j$ integrate by parts in the angle using the vector field in §4.3. With the uniform $H^1_Q$ bounds,
\[
       \left|\int \zeta^2\overline{P_j} I_j\,dQ\right|
             \le C\big[(\sqrt R\sigma_0)^{-1}
                              +(S\sigma_0^2)^{-1}\big]=o(1).
\]
The leading square and the local $L^2_Q$ norm of $m_j$ therefore tend uniformly to zero. In this case §5.3 gives $\|m_1\|_\infty=o(1)$ around the winner.

Suppose instead $\sigma_0<R^{-.43}$. Throughout the disks $\sigma\le 2 R^{-.43}$, so with $\Phi=S(1+\omega_3)$ we have
\[
                   I_j=e^{i\Phi}+O(R^{-.33}),\qquad
                   |\nabla_Q\Phi|\le C R^{.07}.                    \tag{L18}
\]
This uses the fixed index, the depth $O(T)$ and $1+\omega_3=O(\sigma^2)$. For a fixed $0<\delta<1$ take in (L15)
\[
               g=\zeta\min(1,m_j/\delta)
                                  \overline{P_{j+2}-e^{i\Phi}}.
\]
Its $H^1_Q$ norm is at most $C_\delta R^{.07}$ by the preceding bounds. It follows that on each fixed square $E$ of side four in the scaled stereographic coordinates, within the family in §5,
\[
    \int_{E\cap\{m_j>\delta\}}|P_{j+2}-e^{i\Phi}|^2\,dQ=o(1),
       \qquad
    |\{m_j>\delta,\ m_{j+2}\le c_*/2\}\cap E|=o(1),
               \qquad c_*=\sqrt{2\pi}.                             \tag{L19}
\]
The second assertion follows from (L17) since a modulus difference of at least $1/4$ occurs in one of the two approximations. Area can use planar area by the metric comparability. Errors are uniform for fixed $\delta$.

We show that each fixed $m_j$ has $L^2_Q$ norm tending to zero in any fixed enlargement around the winning center; it suffices here to do this for $1\le j\le20$. Otherwise by the uniform supremum, disjointness, (L19) and a fixed covering, a square near the winner has one label, say the first, with
\[
           n=m_j^{(1)},\quad m=m_{j+2}^{(1)},\qquad
           s=\frac{n^2}{\max(m,c_*/8)^2},\qquad
     |\{m\ge c_*/2,\ s\ge s_0\}\cap E|\ge b_0                      \tag{L20}
\]
along a subsequence, for fixed $s_0,b_0>0$ with $b_0\le1$. On $n>0$ the full norms at both indices coincide with these label norms. In particular (L19) bounds the area of $\{n>\delta,\ m\le c_*/2\}$ on every such square.

For $m>c_*/4$ the ratio has the derivative bound
\[
           |\nabla_Q s|
              \le \frac{C}{T m}
                    \|\nabla_Q w_1\|_{L^2(r\ge S-(j+3)T)} .       \tag{L21}
\]
On $n>0$ the entire interval is in $\{\theta_{j+2}=1\}$. The derivative equals $2m^{-2}$ times the real part of the integral of $(\theta_j^2-n^2/m^2)\overline{w_1}\nabla_Q w_1$. The parenthesis is bounded by $C/T$ on that interval, since $n^2/m^2$ there is an average of $\theta_j^2$ and the interval has length at most four. On $n=0$ the derivative vanishes almost everywhere. The $L^2(dQ)$ norm of the radial norm on the right of (L21) is bounded by the localized (L11), the constant bounds for $m_{j+5}$ on fixed enlargements, and (L14) for upper tails.

For clarity we give the passage between squares. If (L20) holds on one square with threshold $v\in[s_0/2,s_0]$ in place of $s_0$, on that square except for area at most one,
\[
                      m\ge c_*/2,\qquad s\ge v-C'/T .              \tag{L22}
\]
Choose $\delta>0$ so small that $m\ge c_*/4$ and $s\ge s_0/4$ imply $n>\delta$. On horizontal and vertical lines discard parameters of total length at most $\eta>0$ in each orientation, with $4\eta<b_0$ and $\eta<1/10$. By Fubini, Chebyshev and the bounds just proved this can ensure on all retained lines
\[
        \int|\partial_l m|^2\le C_\eta,\qquad
        \int_{\{m>c_*/4\}}|\partial_l s|\le C_\eta/T,\qquad
                |\{n>\delta,\ m\le c_*/2\}\cap l|=o(1).
\]
For the last discard sections longer than the square root of the uniform area bound. The line restrictions are absolutely continuous and agree at the selected intersections, since the radial integrals have continuous representatives at each smooth fixed geometry. A retained horizontal line contains a starting point at the required levels by (L20). It cannot descend to $c_*/4$ in either direction: the ratio stays at least $s_0/4$ up to a first descent, and the length from the last $c_*/2$ to the first $c_*/4$ is at least $(c_*/4)^2/C_\eta$. This contradicts the exceptional length. Thus outside a length $o(1)$ on this line, $m\ge c_*/2$ and the ratio drops by at most $C_\eta/T$. Repeat on the retained vertical lines starting from those intersections. The lost area is at most $4\eta+o(1)$ plus the exceptional area, and the ratio drops by at most $2C_\eta/T$. This proves (L22).

Adjacent squares with center steps at most one overlap in at least nine units of area. Thus (L20) propagates with the updated threshold. Move the center along the straight stereographic segment toward the pole until reaching it or traversing scaled distance $80T/\sqrt R$, whichever comes first. These squares stay in the family of §5 up to a fixed enlargement. Indeed stereographic lines through the pole follow the central great circles, the starting offset is bounded in the scaled coordinates, and the metric is $1+o(1)$ throughout. The number of steps is $O(1+T/\sqrt R)=o(T)$, so the threshold stays above $s_0/2$ without changing the radial index. If the pole is reached, (L22) gives the first label on more than half a square invariant under the half-turn. Its reflected label must have disjoint support, a contradiction.

If the chain stops earlier, $S(p_*(\omega)-p_*(\omega_0))\ge 60T$ throughout the last square. To see this write $\vartheta$ for polar angle from $-e_3$. Then $p_*=\cos\vartheta-\sin\vartheta$ and its derivative for decreasing $\vartheta$ is $1+o(1)$ in this patch. The movement toward the pole is $(80+o(1))T$ in physical length at $S$ and the starting offset and final square diameter cost only $O(\sqrt R)$. For $r\ge S-(j+3)T$ with $j\le20$, the score excess is therefore at least $c(T+(r-S)_+)$. The decay of (L5), summed as in (L14), makes $m$ negligible there, contradicting (L22). This proves the uniform small $L^2_Q$ norms near the winner. In particular §5.3 gives $\|m_1\|_\infty=o(1)$ there in this case too.

## 7. Return to the actual incident tube

For the vertical test tube of (L10), all contributing room intervals have radii $S+O(\sqrt R)$, so $\theta_1=1$ throughout them. By (L13) the tube projects into a disk of physical area $O(D_0^2)$ at $S$ within a fixed scaled disk about the winning center. Apply the first positive-part inequality (L2) to $\Psi$; its first two derivatives are uniformly bounded and the support has this same projection bound. By the length-four interval constraint,
\[
       \left|\int e^{-iz}\Psi\,d\beta\right|
             \le \int\Psi\,d|\beta|
             \le C D_0^2\sup m_1=o(D_0^2).
\]
This contradicts (L10). The proof of (L1) is complete.

The local growth conclusion uses the angular energy and backward fraction of a true matched pair, the actual incident value inside the zero extension, the true radiative sign in (L9), and the same two labels on all angular slices. The auxiliary packets are tests against one solution. No additional illumination was applied. An arbitrary mixture need not give (L10) or (L18), and a large local amplitude does not by itself realize any walls. The proof does not rule out matches with the required amplification.
