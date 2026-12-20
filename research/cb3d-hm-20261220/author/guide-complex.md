# Noncircular apertures. A finite exceptional set for all incident directions together

HM author proof for the pure-incident step (O4). The change of frequency below is an analytic test on a fixed opening. A physical experiment uses **only** its prescribed real frequency and direction.

## 1. Plane test on an infinite entrance

Let $D$ be a bounded connected planar domain with smooth boundary, $K=[k_-,k_+]\Subset(0,\infty)$, and $F$ the sum of the full Dirichlet eigenspaces with eigenvalues $\lambda\le k_+^2$ on $D$. Include all multiplicities. We assume
$$
 \text{for every }0\ne w\in F,\ \ 
    \{\sigma\in\partial D:\partial_\nu w(\sigma)\ne0\}
       \text{ is not contained in any supporting line of }D .       \tag{L19}
$$
In particular injectivity of the full normal trace on $F$ suffices when the boundary has no straight segment. This is a finite subspace of interior **transverse** modes. The infinite aperture response is retained. An explicit family meeting (L19) for every band is given in guide-ellipse.md.

Use $X$ the end trace space with squared norm $\sum\sqrt{\lambda_j}|v_j|^2$ in an orthonormal Dirichlet basis and the operators $B,M,K_k$ of (L2) and (L14) with this $D$. Define $T(k):F\to L^2(D)$ at nonthreshold frequencies by
$$
 v=2(M+B)^{-1}s,\qquad u_0=B^{-2}Mv,\qquad T(k)s=u_0-K_kv .         \tag{L20}
$$
Here $s$ ranges over $F$. In particular $Mv=2s-Bv$ and $u_0=2B^{-2}s-B^{-1}v$. The trace $u_0$ is in $H^1_0(D)$. The operator $T$ in this file is unrelated to the pressure operator in (3).

**Theorem.** Under (L19) there is a finite set $\mathcal E\subset K$ containing all transverse thresholds in $K$ such that for every $k\in K\setminus\mathcal E$
$$
  T(k)\ \text{is injective},\qquad
  e^{ik d'\cdot u}\notin T(k)F\quad
          \text{for every }d'\in\mathbb C^2,\quad d'\cdot d'=1 .    \tag{L21}
$$
The dot product in the directional equation is bilinear. In particular the distance to $T(k)F$ is uniformly positive for the real planes on every compact subset of the stated frequencies. We do not allow loss of rank at any of these frequencies.

To see why the aperture test is necessary, suppose a total $U$ solves the Helmholtz problem in the union of $x<0$ and $\mathbb R\times D$, Dirichlet on the vertical side $x>0$, Neumann on $x=0$ outside $\bar D$, incident $p=e^{ikd'\cdot u}$ and outgoing correction at the negative end, with polynomial $L^2(D)$ growth at the positive end. Require $V=U_x$ to have local energy up to the edge. Then in all modes above $F$ the growing exponential is absent, so the traces $v=V(0)$ and $u_0=U(0)$ have $v_j=-b_j u_{0,j}$ there. The differentiated lower end is outgoing with Dirichlet trace $\mathrm{Ext}_0 v$, because $\partial_xp=0$. Matching the lower and upper derivative of $V$ gives
$$
              Mv=B^2 u_0,\qquad (M+B)v\in F.
$$
Indeed the upper coefficients of $\partial_x V$ equal $b_j^2 u_{0,j}$ by separation. The required trace regularity follows also from $v\in X$ and the high-mode relation. Equality on compact subdisks extends in $X'$ by density. The Neumann representation at the negative end gives $u_0=p+K_kv$. Thus $(M+B)v/2$ is an $s$ in (L20) giving precisely the prohibited plane. The lower-end representations follow by odd reflection for the differentiated Dirichlet problem and by even reflection for the undifferentiated Neumann problem, as in guide-pole.md and guide-plane.md. No condition of outgoing propagation has been imposed in the positive tube.

## 2. Analytic family and the large imaginary frequency test

Use the physical branches in the open first quadrant and their continuous values at the positive real and positive imaginary axes. The aperture results (L2)–(L4) use only the energy trace, zero extension, and the compactness of the transverse resolvent. They apply to $D$ unchanged. In particular $M+B:X\to X'$ is invertible along the positive real axis, including cutoffs. In the open first quadrant the square roots have positive real part and the high-mode part of $B$ controls the energy. At $k=i\kappa,\ \kappa>0$, both operators are positive, with $B$ coercive. In the open upper half-plane the free half-space operator is holomorphic by the Fourier formula. Its extension to a neighborhood of a positive real frequency on compact aperture data follows by the outgoing truncation as in guide-pole.md §2, or by the reflected double layer. $K_k$ is entire as an operator on $L^2(D)$ by the integrable kernel and bounded diameter. Thus (L20) is holomorphic near the indicated path sets away from thresholds, and meromorphic in a square-root coordinate through each positive threshold. All branches for repeated eigenvalues use the same radical. In such a chart $M+B$ stays invertible. Only $B^{-2}$ in the formula using $Mv$ can introduce a pole.

In the interior of $D$ each column solves
$$
                      (\Delta_u+k^2)T(k)s=0 .
$$
This follows from $B^2u_0=Mv$ and $(-\Delta_u-k^2)K_kv=Mv$ in the open domain. The latter identity follows by taking the second vertical derivative of the even primitive at the lower aperture, or from the Fourier formula in the upper half-plane and continuation. In particular all its spatial Taylor coefficients at any fixed interior point are holomorphic in $k$, with the same meromorphic convention. For example apply interior elliptic estimates on nested balls to the volume-norm Cauchy formula after removing the local pole.

We claim (L21), including the complex directions, at **every sufficiently large** $k=i\kappa$. If $F=0$ the result is immediate. For $\|s\|_2=1$, $s\in F$, solve on the entire junction with zero Dirichlet faces
$$
       (-\Delta+\kappa^2)Y=2s\,\delta_{\{x=0,u\in D\}} ,
       \qquad Y\in H^1_0 .
$$
The trace of $Y$ is exactly $v$ in (L20) since the two positive Dirichlet-to-Neumann maps at the aperture add to $M+B$. The energy solution is unique by coercivity. The volume solution for nonnegative data is nonnegative by the negative-part test. Its modulus for signed data is bounded by the free-space decaying positive kernel applied to a fixed multiple of $|s|$ (apply to the real and imaginary parts). This comparison follows by the same positive-part test to the difference, since the free field is nonnegative on the Dirichlet faces. In particular for $u\in D$
$$
 |v(u)|\le C\int_D\frac{e^{-\kappa|u-w|}}{|u-w|}|s(w)|\,dw
             \le C_F/\kappa .                                    \tag{L22}
$$
All estimates of $s$ use only a fixed finite-dimensional smooth space. Since $u_0\in H^1_0(D)$ and $K_{i\kappa}v$ has continuous trace by (L22) and integrability, the boundary trace of $G=T(i\kappa)s$ is
$$
            -K_{i\kappa}v,\qquad \sup_{\partial D}|G|\le C_F\kappa^{-2}.
                                                                    \tag{L23}
$$
The trace has this continuous representative, for instance by splitting off a disk of radius tending to zero in the integral.

Take any sequence $\kappa\to\infty$ and pass to $s\to s_\infty$ smoothly on $\bar D$, with unit norm. At every fixed $\sigma$ where $\partial_\nu s_\infty\ne0$ we have eventually
$$
                      |G(\sigma)|\ge c_\sigma\kappa^{-3}.           \tag{L24}
$$
Here are details that avoid any expansion of a variable-domain edge symbol. Rotate by a constant phase and take the real part of $s$ so its inward normal derivative is strictly positive near $\sigma$. On a fixed small neighborhood in $D$ the projected $s$ is bounded below by $c\,\operatorname{dist}(\cdot,\partial D)$, by the zero Dirichlet data and smooth convergence. Split this real load into its positive and negative parts. The negative part is supported at a fixed positive distance from $\sigma$. Its contribution at $\sigma$ after **both** kernels in (L22)–(L23) is exponentially small: keep half of each exponential for integrability and use the triangle inequality on the other half.

For the nonnegative part take the three-dimensional ball of radius $1/\kappa$ centered on the aperture at distance $3/\kappa$ inward along the normal at $\sigma$. It lies inside the junction, and the disk load there is at least $c/\kappa$ for large $\kappa$. Compare from below with the zero-boundary ball solution for this smaller constant load on its equatorial disk. Rescaling to the unit ball shows its trace is at least $c'\kappa^{-2}$ on the concentric disk of radius $1/(2\kappa)$. In the unit ball the positive lower bound follows by integrating the positive Dirichlet Green kernel against the disk load, for example over an annulus with radii between $2/3$ and $3/4$. Equivalently subtract the homogeneous solution with the boundary values of the free positive fundamental solution for each source point and apply the strict minimum principle on the ball away from that point. Integrating the trace on the smaller disk against $K_{i\kappa}$ at $\sigma$ gives (L24).

Consequently the map has no null vector for large $\kappa$. If a nonzero plane were in its image we could normalize $s$ and have $G=A_\kappa\exp(i k d'\cdot u)$ for some nonzero complex $A_\kappa$. Put $\xi_\kappa=\Re(i k d')$. The complex dispersion relation gives $|\xi_\kappa|\ge\kappa$. Pass to $\xi_\kappa/|\xi_\kappa|\to e$. By (L19) choose $\sigma$ as in (L24) with $e\cdot\sigma<\max_{\bar D}e\cdot u$. The ratio of the plane modulus at $\sigma$ to its maximum on the boundary is at most $\exp(-c|\xi_\kappa|)$. This contradicts (L23)–(L24). The argument works for directions varying with $\kappa$, even unbounded complex ones.

## 3. Eliminating every direction simultaneously

Fix $u_*\in D$. Use a basis of $F$ and put $N=\dim F>0$. Evaluate all multi-index Taylor derivatives at $u_*$ of the $N$ columns of (L20). Append the corresponding column for the exponential normalized to be one at $u_*$. Write
$$
    d'=\left((z+z^{-1})/2,(z-z^{-1})/(2i)\right),\qquad z\in\mathbb C^* .
$$
This parametrizes the entire complex conic. Each augmented minor of size $N+1$ is a Laurent polynomial in $z$ with meromorphic coefficients in the frequency charts above. All ranks can be tested by these rows since a Helmholtz solution with zero Taylor series vanishes throughout connected $D$. In particular one fixed minor of the original $N$ columns is not identically zero, by §2.

Let $\mathbb K$ denote the field of meromorphic functions on the connected open first quadrant with meromorphic continuations to local charts at the relevant axes, including the square-root charts on $K$. Use the physical continuations from within the quadrant. The Laurent ideal over $\mathbb K$ generated by all the augmented minors is the whole ring. To see this, if the minors all vanished identically then at any large positive imaginary frequency the rank $N$ would imply membership for every plane, contrary to §2. Otherwise the ideal has a generator by the one-variable Euclidean algorithm after localization at $z$. If proper, its generator can be taken as a positive-degree polynomial with nonzero constant term. Choose a large positive imaginary frequency where its leading and constant terms are nonzero and all coefficients are finite. Also avoid all poles of the coefficients of the Laurent quotients of the minors by the generator. There are at most countably many forbidden points on the imaginary interval since there are countably many minors. At that frequency the generator has a complex root different from zero, and all augmented minors vanish there. Rank $N$ then gives a plane in the image by matching the independent rows and using interior analyticity. This is impossible by §2.

Thus **finitely many** of the minors have a Laurent combination equal to one over $\mathbb K$. On $K$ exclude the thresholds, the poles of the coefficients of this one identity, and the zeros and poles of the chosen nonzero rank minor of the first $N$ columns. These sets are finite by compactness and meromorphic continuation in the threshold charts. At every remaining $k$ injectivity holds and simultaneous vanishing is impossible. This proves (L21). The finite-dimensional orthogonal projections onto the ranges depend continuously on $k$ off the exceptions, by the Gram matrix inverse, giving the stated compact-set positive distance.

In particular no assumption of continuous selection of a direction or an incident amplitude is needed. A separate one-direction zero count would not justify the finite exceptional set obtained here.

