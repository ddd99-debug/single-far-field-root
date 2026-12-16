# NCM36-05. Both signs of absolute phase flux, without even a fluid zero

This is a countertest for applying NCM36-02 to strict nesting. Use the **actual physical total field** for the prescribed coefficient-one pure wave. For some legal smooth toroidal materials $D$ the absolute offset
\[
 \mathcal L_D=D_D(0)-\tfrac12\Re F(d)
\]
is positive, and for others it is negative. In each example $U$ has no zero in $G_D$, the pressure is nowhere zero on the complete boundary, and a meridional loop linking the material has nonzero phase period. Thus neither a one-sided sign nor a globally single-valued phase is forced, even in this nonvanishing class. The examples do not assert a matching pair. They use the geometry in NCM36-through.md, and the deterministic certificate NCM36-sign-check.py in the same directory.

## 1. The ball estimate

Use unit-ball units, $x=1$ or $2$ the wave number. For the solid-ball total $U^0$ put $w^0=e^{-ixz}U^0$, $L(v)=\Re v+0.3\Im v$. We first prove
\[
 L(w^0)>0\quad(r>1),\qquad L(\partial_r w^0)>0\quad(r=1).                    \tag{1}
\]
The following details specify and justify the finite check. Use $r=|X|$, $\mu=z/r$, $H_n(y)=y e^{-iy}h_n^{(1)}(y)$ as in NCM36-04, and
\[
 H_n(xr)=\sum_{j=0}^n c_{nj}r^{-j},\quad
 c_{nj}=i^{j-n-1}\frac{(n+j)!}{(n-j)!j!(2x)^j},\quad
 b_n=-\frac{(2n+1)i^n j_n(x)}{H_n(x)}.
\]
The finite polynomial follows by the Hankel recurrence. With $P_n$ the Legendre polynomial, the outgoing expansion reads
\[
 w^0=1+e^{ix(r-1-r\mu)}\sum_{n\ge0} b_n r^{-1} H_n(xr)P_n(\mu).
\]
Let $A_n=|b_n|\sum_j|c_{nj}|$. For $x=1,2$,
\[
 A_n\le8\,2^n/(2n-1)!! .
\]
Indeed $|j_n(x)|\le x^n/(2n+1)!!$ by its alternating power series, and $|H_n(x)|\ge(2n-1)!!/x^n$. For the last bound, $Y=yh_n^{(1)}(y)$ satisfies $Y''+(1-n(n+1)/y^2)Y=0$. Substitution of $|Y|^2=\sum_j a_j y^{-2j}$ in the differentiated product equation
$(|Y|^2)'''+4(1-n(n+1)/y^2)(|Y|^2)'+4n(n+1)y^{-3}|Y|^2=0$
gives $a_0=1$ and $a_{j+1}=(2j+1)(n(n+1)-j(j+1))a_j/(2j+2)$, all coefficients nonnegative. The top coefficient is $((2n-1)!!)^2$. The ratio $|c_{n,j-1}/c_{nj}|$ is at most $x/(n-j+1)$, so $\sum_j|c_{nj}|\le e^x |c_{nn}|$.

For $1\le r\le4$ put $Q=w^0/(r-1)$, using the derivative at 1. The bounds
\[
 \|Q_{rr}\|_\infty\le\sum_n A_n(n+7)^3/3,\qquad
 \|Q_{\mu\mu}\|_\infty\le\sum_n A_n((n+5)(b+16a+64)+4a+32),
 \quad a=n(n+1)/2,\quad b=a(n-1)(n+2)/4
\]
use $Q=\int_0^1 \partial_r w^0(1+t(r-1),\mu)\,dt$. The bounds for $P_n,P'_n,P''_n$ are $1,a,b$. For example the last two follow by differentiating the Legendre generating series and bounding the coefficients of $(1-e^{i\theta}t)^{-s}(1-e^{-i\theta}t)^{-s}$ by their values at $\theta=0$, where $\mu=\cos\theta$. The radial exponential derivatives cost at most 4 each, the angular ones at most 8, with the mixed phase derivative at most 2. Differentiating $r^{-j-1}$ costs successive factors at most $n+1,n+2,n+3$. These give the stated sums.

The companion script checks the sums for $0\le n\le15$ to be below 1700 and 7100, and $\sum_{n\le15} |b_n|\sum_j |c_{nj}|4^{-j}/4<0.8$. The omitted derivative sums are each below 1 by the bound for $A_n$ (first term at $n=16$, then ratio less than $1/4$). The omitted series for $w^0$ has modulus below $10^{-10}$ for $r\ge1$, and for $\partial_r w^0$ below $10^{-9}$. Thus $r\ge4$ is settled by $|w^0-1|<0.81$.

At grid points $r=1+m/100$, $\mu=-1+i/200$, $0\le m\le300$, $0\le i\le400$, the script checks $L(Q_{15})>0.09$, using the truncated derivative for $m=0$ and the truncated quotient otherwise. The node error is below $2\cdot10^{-8}$ in $L$. Bilinear interpolation from the **true** node values has error in $L(Q)$ at most
\[
 1.3\left(\frac{1701}{8\cdot100^2}+\frac{7101}{8\cdot200^2}\right)<0.057
\]
by the one-dimensional linear interpolation remainder applied successively. This proves (1).

For reproducibility the checker uses outward signed intervals of integers divided by $2^{112}$, with rectangular complex multiplication. Its exponential starts with the Taylor sum to degree 108 at real arguments of modulus $\le14$, widened by one dyadic unit in each component, valid by $14^{109}/109!<2^{-112}$ using the integral Taylor remainder on the imaginary axis. Successive angular nodes multiply the previous enclosures by the fixed phase step for that row. The $j_n$ series ratios are $-x^2/(2j(2n+2j+1))$ from term $j-1$ to term $j$, so widening by the absolute value of the last term encloses the remainder. The script uses no floating point operations. The executed lower bounds for $1000 L(Q_{15})$ on the grid are 103 at $x=2$ and 227 at $x=1$. Its endpoint enclosures, with the tail included by rounding a little further, give the following boxes for $e^{-ixz}q$:
\[
\begin{array}{c|cc}
 x & S_- & N\\\hline
 1 &[1.427,1.430]+i[-2.368,-2.365]&[.539,.542]+i[.721,.724]\\
 2 &[1.627,1.630]+i[-4.359,-4.356]&[-.131,-.128]+i[.775,.778].
\end{array}
\]
Consequently $\Im(\bar q_S q_N)<0$ at $x=1$ and $>0$ at $x=2$ (multiply the dephased product by $e^{2ix}$, for example using $-.757<\sin4<-.756$ and $-.654<\cos4<-.653$). Write $\arg_L$ for the argument on $L>0$ equal to zero at 1. In both cases
\[
 \Delta=2x+\arg_L(e^{-ix}q_N)-\arg_L(e^{ix}q_S)\in(\pi,3\pi).
                                                                    \tag{2}
\]
Indeed the north argument is positive, the south argument negative and their difference less than $\pi$. For $x=1$ also use the negative sine of $\Delta$.

## 2. Choosing a consistent phase in each part of the physical fluid

Apply the aperture construction of NCM36-04 now at $x=1,2$. Its Dirichlet argument remains valid since $x<\pi$. The same high degree Hankel bounds needed for the outer variational problem follow at any fixed argument here from the positive coefficients of $|H_n|^2$ above, which increase with $n$ term by term, giving $|h_{n-1}^{(1)}/h_n^{(1)}|\le1$. All sign conclusions of the flux calculation therefore hold, with $\Phi$ negative at 1 and positive at 2.

For control of the *field* direction in the screen interior we record a small refinement. Let $m$ be the compliance of the single north cap for the $M$ form in NCM36-04, with unit constant forcing. It is real and comparable to $\epsilon^3$ by the same bump estimate and is the same on the south cap. Then
\[
 G_N=m q_N+O(\epsilon^4),\qquad G_S=m q_S+O(\epsilon^4).                  \tag{3}
\]
In fact the two single-cap solutions added after multiplication by the respective $q$ values solve the two-cap $M$ problem up to a functional of norm $O(\epsilon^{9/2})$. The off-diagonal kernel of $M$ is smooth at separated arguments, as $M$ is the difference of the interior and outgoing-decaying exterior **Laplace** DtN maps on the unit sphere. The error follows by the $O(\epsilon^3)$ single-cap $L^1$ norms and the $O(\epsilon^{3/2})$ test bound. The larger $O(\epsilon^{5/2})$ form-norm error already present in NCM36-04 gives (3).

Away from the two poles the screen interior total divided by $m$ thus converges locally smoothly up to the spherical boundary to
\[
 q_N P(X,N)+q_S P(X,S_-),
\]
where $P$ is the interior Helmholtz Poisson kernel. This follows from separated-kernel smoothness and the $L^1$ bound on $g$. The exterior total converges there to the solid-ball total up to the wall by the corresponding exterior kernel, and uniformly to the far asymptotics with bounded amplitude. Since the two pressures are not collinear, choose an open half-plane through the origin containing them both. Its arguments use the shorter arc of length less than $\pi$. The limit interior field belongs to this half-plane throughout the ball because the kernels are positive. Its normal derivative **into the ball** belongs to the same half-plane away from the poles by the boundary point lemma. The strict sector condition on the exterior side is (1) after division by the plane.

Here is explicit control near the holes to justify the phase choices. Fix very narrow convex open sectors about $q_N$ and $q_S$ respectively, chosen so that each lies inside the interior half-plane and, after division by the local plane near that pole, inside $L>0$. On the sphere of a sufficiently small fixed spatial ball about either pole, the exterior limit field near that pole lies strictly in its chosen sector wherever nonzero and the same holds for the derivative into the exterior at the wall. This follows from the simple radial zero and pressure continuity. On the portion in the interior ball the corresponding assertion for the normalized limit follows from dominance of the near Poisson kernel over the remote one, including after taking the boundary derivative. Indeed the positive Helmholtz kernel dominates the Laplace kernel $(1-r^2)/(4\pi |X-N|^3)$ for source $N$ by comparison at $x<\pi$ (the difference solves the positive Dirichlet resolvent problem with right side $x^2$ times the Laplace solution, first for smooth nonnegative data). The remote kernel is $O(1-r)$ uniformly near $N$. The same comparison applies at $S_-$. One may first choose narrower sectors for these limit assertions.

Fix the spatial balls, disjoint, then take the aperture chord $\epsilon$ sufficiently small. On the complement of the spatial balls the strict sector conditions persist on either side, including the indicated narrow-sector conditions on the boundaries of the spatial balls. This uses $C^1$ convergence to the nonzero fields and strict inward derivatives on compact wall pieces, integrating along short normals near those pieces. At infinity use the bounded outgoing amplitudes. Finally keep this $\epsilon$ fixed and take the positive thickness $\delta$ sufficiently small. All these strict conditions persist for the genuine smooth body. Away from the cap edges the two sheets of the thickening are smooth graphs converging in every derivative to the sphere. The strong $H^1$ convergence in NCM36-04 and local Dirichlet boundary estimates after flattening these graphs give the needed $C^1$ convergence on compact patches on each side, and the convergence near the far sphere gives uniform outgoing estimates by representation. These boundary assertions can be made on a slightly wider compact collar of the spatial ball boundaries, away from the caps, so a varying wall location causes no loss.

Inside each small spatial ball the two defining real projections of its narrow sector are nonnegative on the boundary of the fluid portion and zero on the material. They are therefore nonnegative throughout by the maximum principle below the first Dirichlet eigenvalue of the small ball, and strictly positive in the fluid by the strong principle. Identical vanishing of a real projection on an open set is impossible by continuation to the far plane. The boundary point lemma gives strict derivatives into the fluid at each smooth material boundary point inside the spatial balls as well. This establishes the nonvanishing assertions on the full physical body without any assumption about vortices. The same reasoning works throughout the open throats.

## 3. Exact jump and the physical sign

Split the genuine fluid at $r=1$. Its inside has an argument of $U$ in the chosen interior half-plane. Its outside has the argument $xz+\arg_L(U/p)$. These are choices in the two regions separately. At the two open connections on $r=1$ the difference, inside minus outside, is constant on each connection and is a multiple of $2\pi$. Its north value minus its south value is $-2\pi$ by (2). To see this, deform the arguments at the two connections within their narrow sectors to those of the reference pressures, and the heights to $1,-1$ respectively. The integer jumps cannot change during that deformation. The inside north-minus-south argument is the representative of $\Delta$ in $(-\pi,\pi)$ and the outside one is $\Delta$. The difference is unchanged after subtraction of $xz$ from both lifts.

Integrate the local identity for $I_0$ in NCM36-02 on these two regions using these lifts of $\arg(U/p)$ themselves, normalized to zero at infinity. The wall terms vanish, including $\partial_\nu |U|^2$, and the derivative terms on the splitting surface cancel. The forward term at infinity is $\tfrac12\Re F(d)$. Denote the true equatorial through-flux by $\Phi_\delta=2\pi\Psi_{\Gamma_{D_\delta}}$. The north and south fluxes out of the inner region are $\Phi_\delta$ and $-\Phi_\delta$ by conservation on the two half-balls. Hence
\[
 \boxed{\mathcal L_{D_\delta}=-2\pi\Phi_\delta.}
\]
The lifts are bounded on compact parts and smooth up to regular wall points on each side after division by the simple normal defining factor there. Thus the computation can also be performed by deleting thin collars and taking limits, including at the cutting circles. The strict signs of $\Phi_\delta$ from NCM36-04 give positive $\mathcal L$ at 1 and negative $\mathcal L$ at 2. Under rescaling by $x/k$ both the flux and this offset acquire the same positive factor. The signs and the nontrivial phase period persist at any specified wave number, with no incident correction.

This falsifies a universal **single-body** sign inference for the angular pushforward in NCM36-02. It does not control how much that quantity can change for **two bodies having the same outgoing field**. That remains the missing comparison.
