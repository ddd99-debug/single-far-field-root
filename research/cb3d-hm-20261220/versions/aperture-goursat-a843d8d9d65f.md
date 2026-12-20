# Removing the planar aperture by common radial continuation in two characteristic variables

HM author proof. This note starts with the planar single layer obtained in mirror-lens.md. The negative annulus must be analytic up to its **inner** circle on its annular side. The actual positive closing wall through that circle is only assumed smooth. In particular we do not identify it with the analytic extension of the annulus. The proof works with the actual specified horizontal plane and the complete aperture density. All auxiliary continuations used at the edge are local.

## 1. The statement

Use $X=(x,u)\in\mathbb R\times\mathbb R^2$, $r=|u|$, $u=r e(\ell)$ with $e(\ell)=(\cos\ell,\sin\ell)$. Let $R>0$, $I=\{|u|<R\}$ on $x=0$, $k>0$, $p(X)=\exp(ikd'\cdot u)$ for real $|d'|=1$. Put $s=r-R$. Suppose that
$$
 W(X)=p(X)+2\int_I
             \frac{e^{ik|X-(0,v)|}}{4\pi |X-(0,v)|}\,h(v)\,dv,
      \qquad X\notin\{0\}\times\bar I ,                            \tag{A1}
$$
with $h\in C^\infty(\bar I)$. Assume the following facts.

1. The one-sided plane trace $W(0,u)$ on $I$ is smooth up to the circle. The density $h$ is real analytic on $I$. The trace and the density may be complex valued.
2. For some $\delta>0$ the real graph function $F(s,\ell)$ for $0\le s<\delta$ is real analytic up to $s=0$, periodic in $\ell$, with
$$
          F(0,\ell)=0,\qquad F_s(0,\ell)<0,\qquad
                         F(s,\ell)<0\quad (0<s<\delta).
$$
For $0<s<\delta$ the field satisfies
$$
                       W(F(s,\ell),(R+s)e(\ell))=0 .               \tag{A2}
$$

Then these hypotheses are inconsistent. In fact they first force $h=0$ near the rim inside the disk, hence on all of $I$, after which (A2) contradicts the nonvanishing plane.

For the application one needs the same $W$ in (A1)–(A2). The argument does not assume that any solution of a lens eigenvalue problem has this representation. The field in (A1) is even in $x$ and satisfies Helmholtz off the disk. In particular on the exterior plane it has zero $x$ derivative. On $I$ the derivative from $x<0$ is $h$ under this normalization. For example the singular part of its differentiated kernel from $x=-a$, $a>0$, is
$$
       \frac{a}{2\pi(a^2+|u-v|^2)^{3/2}},
$$
the planar approximate identity of mass one. The derivative of the remainder of the kernel contributes zero in the limit on compact subdisks, by its local bound and pointwise limit.

In the two-room application of mirror-lens.md a genuine match gives smooth traces and derivatives from the true own side at the inner circle, including the approach over the open disk. The values on $I$ are interior traces of a source-free Helmholtz solution and thus real analytic there. The agreement with (A1) from below, the graph zero on the negative annulus and the global representation follow from that paper's continuation argument under its hypotheses. This is where the positive closing wall and its genuine field enter. Attainment of the negative-room pressure alone does not supply the assumed smoothness and hence is not contradicted by this proof.

## 2. The source is flat, and the exterior plane trace has full sectorial jets

Extend $h$ by zero on the plane outside $\bar I$. We first prove that this extension is smooth. Induct on the order $m\ge0$ of derivatives at the circle, assuming all lower ones already vanish there. Fix a point of the circle and take a constant unit vector $e_0$ equal to its outward normal. As a plane distribution the derivative of order $m+1$ of the extended density in this direction is
$$
 {\bf1}_I\,\partial_{e_0}^{m+1}h
       -(e_0\cdot n)\,\partial_{e_0}^m h\,d\sigma_{\partial I} ,
                                                                    \tag{A3}
$$
where $n$ is the varying outward normal. This follows by integration by parts since all boundary products at earlier derivative orders vanish. Convolve with the trace kernel $e^{ik|u|}/(2\pi|u|)$ in (A1), which is locally integrable. The bounded area density gives a uniformly bounded contribution in a neighborhood of the point. The line term along an interior normal approach at distance $a$ has leading coefficient its density at the point times $\pi^{-1}\log(1/a)$, up to a bounded error. Indeed in arclength $t$ about the point the squared distance is $a^2+t^2+O(a t^2+|t|^3)$, the density difference is $O(|t|)$ and the exponential differs from one by $O(\sqrt{a^2+t^2})$. Integration of the resulting error terms is bounded. The remaining leading integral uses $\int_{-c}^c (a^2+t^2)^{-1/2}dt=2\log(1/a)+O(1)$.

The one-sided trace in (A1) is precisely the convolution plus $p$ by dominated convergence. The assumed bounded interior derivative of that trace forces $\partial_{e_0}^m h=0$ at the point. All other components of the order-$m$ jet follow by tangential differentiation of the order-$(m-1)$ zero jets if $m>0$. For $m=0$ this gives the value directly. Induction proves flatness. The zero extension is now in $C_c^\infty(\mathbb R^2)$.

In particular $W$ on the lower half-space is smooth up to the full plane. For detail, tangential derivatives of the single layer follow by differentiating the compact smooth density in convolution. Their one-sided normal derivatives have continuous traces by the approximate identity above, and the equation then gives all higher normal derivatives up to the boundary. The plane trace is smooth across the rim and the odd normal derivatives from below have zero jets on the rim. Nothing here implies analyticity there.

Write
$$
                 D(s,\ell)=\sqrt{R+s}\,W(0,(R+s)e(\ell)),
                                      \qquad s>0 .                  \tag{A4}
$$
For every real $\ell$ this is holomorphic in complex $s$ on a right half-disk $0<|s|<s_*,\ \Re s>0$. In fact, for $v=\rho e(\psi)$ the squared distance in the trace kernel is
$$
       (R+s-\rho e^{i(\psi-\ell)})
       (R+s-\rho e^{-i(\psi-\ell)}).
$$
Use the two square roots positive on positive real arguments, giving the actual distance for real $s>0$. Each factor has modulus at least $R-\rho$ and has positive real part in the half-disk. A fixed number $j$ of $s$ derivatives of the kernel is bounded by $C_j(R-\rho)^{-1-j}$ there, after increasing the constant for $R-\rho$ bounded away from zero. This follows also by a Cauchy circle of radius $(R-\rho)/2$ in the two factors. Flatness gives uniform integrable majorants for every $j$. Thus all these derivatives are bounded in the half-disk, uniformly in real $\ell$, and have limits at $s=0$ agreeing with the plane derivatives. The square root of $R+s$ and the plane factor cause no difficulty.

## 3. A finite-order lemma and the angle

We will use the following local fact twice. Let a Helmholtz solution on the mixed wedge
$$
         0<s<\delta,\qquad F(s,\ell)<x<0
$$
be smooth up to its faces and the edge, zero on the lower graph and have zero $x$ derivative on the plane. If it vanishes to infinite order at a point of the edge, it vanishes on a neighborhood in the wedge. Here the homogeneous boundary conditions are required only on the indicated faces.

To prove the fact, reflect evenly through the plane. The reflected solution solves Helmholtz in the lens $F(s,\ell)<x<-F(s,\ell)$, $s>0$, and has zero Dirichlet data on both faces. Multiply by $e^{kt}$ in one additional real variable $t$ to obtain a harmonic function $u$ in dimension $n=4$, and center the coordinates $X$ at the chosen edge point with $t=0$. The product domain has two smooth faces meeting transversely, with an interior direction pointing radially out from the disk. On both faces close to the point their outward normals $\nu$ therefore satisfy $e_s\cdot\nu\le-c_0<0$, where $e_s$ is this fixed radial direction at the point. Taylor expansion on each face gives $|X\cdot\nu|\le C|X|^2$.

A local change of coordinates by two spherical inversions gives the exact favorable radial sign. With $c=-M e_s$ take
$$
       Y=\Psi_c(X)=\frac{X-c|X|^2}{1-2c\cdot X+|c|^2|X|^2}.
$$
Take $M$ sufficiently large and then the neighborhood sufficiently small. The map has inverse $\Psi_{-c}$ and is conformal with positive dilation, as also follows from writing it as inversion, translation by $-c$ and inversion. Differentiation gives
$$
       D\Psi_{-c}(Y)Y=(1-2c\cdot X)X+c|X|^2 .
$$
The scalar product of this vector with $\nu$ is nonnegative by the preceding bounds. Thus $Y\cdot\tilde\nu\ge0$ on both new faces, where $\tilde\nu$ is the new outward normal. By the Kelvin rule the transformed function
$$
   \tilde u(Y)=(1+2c\cdot Y+|c|^2|Y|^2)^{(2-n)/2}
                                      u(\Psi_{-c}(Y))
$$
is harmonic, has the same zero Dirichlet data and preserves infinite order. The rule follows by applying the ordinary inversion identity
$\Delta(|Y|^{2-n}u(Y/|Y|^2))=|Y|^{-n-2}(\Delta u)(Y/|Y|^2)$ twice. All maps and weights in the displayed composed formula are smooth and nonsingular at the point.

For clarity let $H(a)$ be the integral of $|\tilde u|^2$ over the sphere of radius $a$ inside the new domain and $E(a)$ the integral of $|\nabla\tilde u|^2$ in the corresponding cut ball. Unless $\tilde u$ vanishes locally, $H>0$ for small radii, by integration by parts and the zero face data. Suppressing the domain cut on spherical integrals, we have for almost every small $a$
$$
  E=\Re\int_{\partial B_a}\bar{\tilde u}\,\partial_a\tilde u,\qquad
  H'=\frac{n-1}{a}H+2E,\qquad
  E'\ge\frac{n-2}{a}E+2\int_{\partial B_a}|\partial_a\tilde u|^2 .
$$
For the second identity use the zero extension of $\tilde u$ across the Dirichlet faces. For the third use the divergence of $Y|\nabla\tilde u|^2-2\Re((Y\cdot\nabla\bar{\tilde u})\nabla\tilde u)$, whose face flux is $-(Y\cdot\tilde\nu)|\partial_{\tilde\nu}\tilde u|^2\le0$. The functions considered are smooth to the faces with bounded derivatives up to the edge, so the integrals hold by Lipschitz integration by parts or cutting away a tube and passing to the limit. The radial functions are locally absolutely continuous away from zero. Cauchy–Schwarz gives $(aE/H)'\ge0$. Integrating the formula for $H'$ using the upper bound on this frequency gives a lower power bound for $H$, incompatible with infinite order. This proves the fact, also for complex fields.

Apply it to $W$ restricted to the wedge. This solution cannot vanish on any open set, since continuation to negative infinity would contradict (A1). There is a smallest degree $N$ for which its transverse Taylor polynomial in $(s,x)$ has a nonzero degree-$N$ coefficient somewhere along the circle. Otherwise all transverse and tangential jets would vanish at every edge point. We have $N\ge1$ by (A2). Every lower coefficient vanishes identically on the circle. The degree-$N$ homogeneous part is harmonic in $(s,x)$ since the two principal transverse derivatives are the only contributions of degree $N-2$ in cylindrical coordinates. This is automatic at degree one. By the zero Neumann condition the polynomial is a multiple of $\Re(s+i x)^N$ with complex coefficient. On an arc of nonvanishing coefficient the zero graph trace forces
$$
             \cos(N\alpha(\ell))=0,\qquad
             \alpha(\ell)=\arctan(-F_s(0,\ell))\in(0,\pi/2).
$$
Hence $\alpha$ is constant there and by real analyticity on the whole circle. Denote this angle by $\alpha$. Its rationality is a consequence. We need only its constancy and the strict inequalities $0<\alpha<\pi/2$.

## 4. An angular strip through the vertex

Choose $\beta$ with $\alpha<\beta<\pi/2$. On a sufficiently small pointed sector
$$
                  0<|s|<a,\qquad |\arg s|<\beta
$$
the trace $D$ is jointly holomorphic with the angular variable on a strip $|\Im\ell|<b$ for some $b>0$. It is bounded there and has full Taylor asymptotics at zero, uniformly with that strip after shrinking it once. Full Taylor asymptotics here mean that for every $j$ the error after truncating before degree $j$ is bounded by $C_j |s|^j$. No bound on the growth of $C_j$ is needed.

### Analytic angular translations for real $s$

Work on the mixed wedge cut at a small fixed $s=a_0>0$. Impose the actual trace of $W$ on that lateral face. The form with integrand $\nabla w\cdot\nabla\bar v-k^2 w\bar v$ is coercive on functions with zero Dirichlet data on the graph and the lateral face, after decreasing $a_0$. Indeed integration in $x$ using the zero graph trace bounds the squared volume norm by $\max |F|^2$ times the squared gradient norm. Take a smooth cutoff $\chi(s)$ equal to one on the first half and zero near $a_0$. For real small $\eta$ the map
$$
       (s,\ell,x)\ \longmapsto\
       \left(s,\ell+\eta\chi(s),
            x\,\frac{F(s,\ell+\eta\chi(s))}{F(s,\ell)}\right)
$$
preserves the domain, each face and the data on the lateral face. The ratio extends analytically in $\eta$ with uniform bounds also for first spatial derivatives, since $F/s$ is analytic and bounded away from zero. Cylindrical coordinates here are nonsingular. Thus the pulled-back volume matrices and mass factor are analytic in $\eta$ in $L^\infty$ on a complex neighborhood of zero. One uses the analytic extensions of the real change-of-variable formulas, including the ordinary matrix transpose. The lateral trace has a fixed $H^1$ lifting, for instance the undeformed solution itself. The inverse on the zero-data space is analytic by the operator Neumann series. For real $\eta$ the obtained $H^1$ function is the actual composition with the map, by uniqueness. This proves analyticity of the family in energy norm.

The plane trace on the first half gives the analytic translation orbit of $D(s,\ell)$ in $L^2((0,a_0/2)\times S^1)$. The trace bound follows also by integration along the vertical segments from the graph. Consequently its angular Fourier coefficients $D_m(s)$ satisfy
$$
               \|D_m\|_{L^2(0,a_0/2)}\le C e^{-b_0|m|}
$$
for some $b_0>0$. Indeed the $m$th angular component of the orbit is $e^{im\eta}D_m$ on the real axis, hence at both signs of a sufficiently small imaginary translation. By the bounds in §2 all $\partial_s D_m$ are uniformly bounded on this real interval. One-dimensional interpolation therefore gives $\sup_{0<s<a_0/2}|D_m(s)|\le C e^{-b_1|m|}$ for some $b_1>0$.

### Transfer to complex $s$

The coefficients $D_m$ are uniformly bounded in the right half-disk by §2. For $s_0>0$ sufficiently small write $s=s_0 e^\lambda$ and take the rectangle
$$
            -1<\Re\lambda<1,\qquad 0<\Im\lambda<\beta',
                   \qquad \beta<\beta'<\pi/2.
$$
On its lower edge the Fourier bound is exponential, and elsewhere there is a uniform bound. Applying the maximum principle to the logarithm of the modulus gives an exponential bound at $\lambda=i\phi$, $0\le\phi\le\beta$, with reduced exponent independent of $s_0$. Explicitly, a harmonic lower barrier for the influence of the bottom edge is
$$
 \cos(\pi\Re\lambda/2)
       \frac{\sinh(\pi(\beta'-\Im\lambda)/2)}
            {\sinh(\pi\beta'/2)} .
$$
It vanishes on the other three edges and is between zero and one on the bottom. The reflected rectangle gives the negative angles. We have obtained $|D_m(s)|\le C e^{-b_2|m|}$ on the indicated pointed sector for a fixed smaller radius.

An angular strip of fixed positive width works for all radial derivatives. Indeed along each ray the $2j$th radial derivative of $D_m$ is bounded by $C_{2j}$ independently of $m$ and of the ray, by §2. A forward difference formula at $2j$ distinct nodes with step $t$, exact through polynomial degree $2j-1$, bounds the derivative of order $j\ge1$ on a smaller radius by
$$
                    C_j\big(t^{-j}e^{-b_2|m|}+t^j\big).
$$
This follows by Taylor expansion at the base point. Taking $t$ a small fixed multiple depending on $j$ of $e^{-b_2|m|/(2j)}$ gives exponential decay with exponent $b_2/2$ for every $j$. A derivative along the ray differs from the complex derivative only by a unit phase to the corresponding power. The derivative limits at zero are independent of direction by §2. Summing the Fourier series on a strip $|\Im\ell|<b<b_2/2$ now proves the claimed holomorphy, the uniform derivative bounds and the common Taylor asymptotics by integration along each ray.

## 5. The two characteristic variables

Use
$$
 z=s+i x,\qquad w=s-i x,\qquad
 Y=\sqrt{R+s}\,W .
$$
For the moment the last equality is only on physical points of the wedge. We will use $z,w$ as independent complex variables. By direct differentiation the equation becomes
$$
   Y_{zw}=\mathcal L(z,w)Y,\qquad
   \mathcal L(z,w)=-\tfrac14
       \left(k^2+\frac{\partial_\ell^2+1/4}{(R+(z+w)/2)^2}\right).
                                                                    \tag{A5}
$$
Here $s=(z+w)/2$, and the angular derivative acts at fixed $z,w$. This retains the three-dimensional radial term. All coefficients are bounded and holomorphic on a fixed small bidisk. The operator is symmetric under exchange of $z,w$ and contains at most two angular derivatives.

We first construct a bounded holomorphic solution with $z,w$ in the pointed sector of §4, with a smaller common radius and angular strip. This sector is convex after adding its vertex. Use the diagonal Cauchy formula
$$
 Y(z,w)=\tfrac12(D(z)+D(w))
       -\tfrac12\int_w^z\int_w^z \mathcal L(v,t)Y(v,t)\,dt\,dv ,
                                                                    \tag{A6}
$$
suppressing the angular argument. The segments are straight and the derivative in the integral is taken at fixed integration coordinates. The formula is symmetric in $z,w$. The solution by successive substitution satisfies the equation since the mixed derivative of the double integral is the negative sum of its integrand at $(z,w)$ and $(w,z)$. It also has $Y(z,z)=D(z)$ and $Y_z=Y_w$ there by symmetry.

Here and below successive substitution uses the following estimate for angular differentiations. When $n$ applications of the integral operator are made, reserve a total angular strip width $b_*>0$ between the initial strip of the data and the smaller strip of the estimate. Bound each operator $\mathcal L$ by Cauchy on an angular circle of radius $b_*/n$, at the then fixed $v,t$. The cost is at most $C(n/b_*)^2$ per step, after taking $b_*<1$. When nested integrals occur inside the differentiated function, this is Cauchy applied to that whole holomorphic function, without any assumption of commutation with its integration limits. The shifts of the angular argument have total length at most $b_*$.

For (A6) the absolute integration volume at step $n$, counting the factors $1/2$, is $|z-w|^{2n}/(2n)!$. This follows by induction since
$$
       \tfrac12\int_0^1\int_0^1 |a-b|^{2j}\,da\,db
                                =\frac1{(2j+1)(2j+2)} .
$$
The product of the angular costs and this bound gives a convergent geometric majorant after reducing the common radius. Hence the series defines a bounded holomorphic $Y$ including continuous vertex values when either variable goes to zero. More precisely, uniform convergence on a slightly larger strip justifies applying $\mathcal L$ to the sum on a smaller strip, and the equation then holds there.

The finitely many substitutions needed for any fixed Taylor order preserve polynomial asymptotics in $(z,w)$ with coefficients holomorphic in the angular variable. Indeed this follows by multiplication, angular Cauchy differentiation and segment integration of the polynomials and their uniform remainders. The tail starting with $n$ substitutions is $O((|z|+|w|)^{2n})$ by the same majorant. Thus $Y$ has full Taylor asymptotics at the pair of vertices. This step uses no convergence of a formal Taylor series.

For real $s>0$ and $x$ near zero, the constructed field divided by $\sqrt{R+s}$ agrees with $W$ by the common value and zero derivative on the exterior plane. For instance both solve Helmholtz analytically near each of those free plane points, and the two Cauchy traces determine all derivatives. Since $\beta>\alpha$, after reducing the radius the physical mixed wedge including both faces away from the rim is covered by these complex sectors. Continuation gives agreement throughout the wedge and zero graph data on its lower face. In particular $Y(0,0)=0$.

### Goursat reconstruction

Write $a(z,\ell)=Y(z,0,\ell)$. It is bounded and holomorphic on the initial pointed sector, has the full Taylor asymptotics just proved, and $a(0)=0$. Integration of (A5), using symmetry, gives
$$
       Y(z,w)=a(z)+a(w)
                    +\int_0^z\int_0^w \mathcal L(v,t)Y(v,t)\,dt\,dv.
                                                                    \tag{A7}
$$
One may first integrate avoiding zero and then pass to the endpoints by boundedness on a slightly smaller angular strip. In general we denote by $\mathcal G[a]$ the solution of (A7) for bounded data on any finite interval of arguments on the logarithmic cover of the punctured disk. Use the indicated argument on each ray from zero. The data will always tend to zero at the vertex. The two entries $a(z)$ and $a(w)$ may also initially be specified separately on two different intervals of arguments. The two radii are at most a common small bound. Radial integration of a bounded holomorphic function is a holomorphic primitive on the cover, as follows by deformation of the path at a small inner radius whose contribution tends to zero.

The $n$th integration volume is now $|z w|^n/(n!)^2$, since both radial integrations are ordered. The angular Cauchy cost is as before. Thus (A7) has a convergent series solution on smaller radii and strips. Any two bounded holomorphic solutions agree after such shrinking by iterating their difference with zero free term. The same estimates prove full Taylor asymptotics whenever the data have them, by the finite-substitution argument for (A6). In particular the formula recovers the original $Y$ on its initial product of sectors.

## 6. Passing from one sector to the next

At fixed angular coordinate, the analytic graph is parametrized by
$$
             z=s+iF(s,\ell),\qquad w=s-iF(s,\ell).
$$
By analytic inversion at the rim it has equation
$$
           z=T(w,\ell),\qquad T(0,\ell)=0,\qquad
           T_w(0,\ell)=e^{-2i\alpha}.                              \tag{A8}
$$
Indeed the last derivative is $(1+iF_s)/(1-iF_s)$ at zero. The inverses and estimates hold on common small complex disks and an angular strip by periodicity and compactness. For lifted arguments we always use the branch
$$
           \arg T(w,\ell)=\arg w-2\alpha+O(|w|).
$$
This notation means the continuous lift determined by the analytic factor $T/(e^{-2i\alpha}w)$ near one. Shrink the initial angular strip so that (A8) holds uniformly and
$$
       |T_w|\le C,\qquad |T_\ell|\le C|w|,\qquad |T(w,\ell)|\le2|w| .
                                                                    \tag{A9}
$$

Consider an interval of arguments $J$ of width less than $\pi$ and another interval $J'$ obtained by shifting $J$ by $2\alpha$ and removing a small margin from each end. The margin is chosen to leave a nonempty overlap. By reducing radii $T$ maps the whole new sector into the old sector in these lifted arguments. Suppose $a$ is known in the old sector with full Taylor asymptotics, and $Y=\mathcal G[a]$ there satisfies
$$
                        Y(T(w,\ell),w,\ell)=0
               \quad\text{for } \arg w\in J\cap J'.                 \tag{A10}
$$
For the first step this identity follows from the physical graph. For each fixed real $\ell$, the arc $w=s-iF(s,\ell)$ for small real $s>0$ lies strictly in the overlap when $J=(-\beta,\beta)$ and the margin is less than $\beta-\alpha$. Its angle tends to $\alpha$. Analyticity in $w$ gives (A10) throughout the connected overlap, and analyticity in $\ell$ extends the identity to the strip. The subsequent steps will inherit (A10) from the transfer itself.

For $\arg z\in J$ and $\arg w\in J'$ solve the equation
$$
   P(z,w,\ell)=a(z,\ell)-a(T(w,\ell),\ell)
      +\int_{T(w,\ell)}^{z}\int_0^w
                \mathcal L(v,t)P(v,t,\ell)\,dt\,dv .               \tag{A11}
$$
The first segment lies in the old sector by convexity, the second is a radial segment in the new sector. Take $|z|<A,\ |w|<A/2$ so the endpoints and the segments remain in their respective disks by (A9). The values at a zero endpoint are taken by continuity. In (A11) both entries in the free term use **old** data. This is the significance of the graph boundary condition. The derivative in $\mathcal L$ acts with $v,t$ fixed, also when the outer integration limit depends on $\ell$.

### Two integration factorials with varying endpoints

We prove convergence and uniqueness of (A11). Simply estimating the outer segment by its length at each substitution would lose an integration factorial needed for the second angular derivatives.

As for (A6), use nested angular Cauchy circles during $n$ substitutions, with shifts of length at most $b_*/n$ at each step. At step $j$, starting from $z_0=z,w_0=w,\ell_0=\ell$, put
$$
                   B_j=T(w_{j-1},\ell_{j-1}).
$$
The variable $w_j$ runs from zero to $w_{j-1}$ on the same ray. The new variable $z_j$ runs on the segment from $B_j$ to $z_{j-1}$. The inner evaluation of the differentiated function, at these fixed integration points, uses $\ell_j$ on the Cauchy circle about $\ell_{j-1}$ or its center. Thus the full sum of angular displacement lengths is bounded by $b_*$. The angular factors in absolute value cost at most $[C(n/b_*)^2]^n$, using normalized circle measures and absorbing the finite sum of terms at each step.

By (A9) one has the crucial estimate
$$
 \sum_{j=1}^{n-1}|B_{j+1}-B_j|
     \le C\left(\sum_{j=1}^{n-1}|w_j-w_{j-1}|
                         +|w|\sum_{j=1}^{n-1}|\ell_j-\ell_{j-1}|\right)
     \le C(1+b_*)|w|.                                               \tag{A12}
$$
This follows by varying the radial coordinate along the ray and the angular coordinate along its complex segment. Both stay in the indicated holomorphic domains. The first variation sum is bounded by $|w|$ since the successive ray lengths decrease.

Now measure each outer integration position from its previous point by
$$
                 l_j=|z_j-z_{j-1}|.
$$
Its absolute line element is $dl_j$. Since $z_j$ lies on the segment to $B_j$,
$$
 |z_j-B_j|=|z_{j-1}-B_j|-l_j,\qquad
             \sum_{j=1}^n l_j
              \le |z_0-B_1|+\sum_{j=1}^{n-1}|B_{j+1}-B_j|
              \le C' A .                                          \tag{A13}
$$
For fixed choices of the ray lengths and angular shifts, the iterated outer integration volume is therefore bounded by the simplex volume $(C'A)^n/n!$. Indeed the arclength parametrization at each step is taken with all previous points fixed, so changing to the successive $l_j$ costs no Jacobian. A zero-length segment contributes zero. The angular Cauchy parameters may be taken independent of the spatial points, and the subsequent $B_j$ depend only on the previous ray and angular choices. Thus these bounds apply directly to the absolute integrals by Fubini. The ray lengths supply $|w|^n/n!$. In total the $n$th iterate of the integral part on a bounded function has norm at most its starting bound times
$$
                    [C(n/b_*)^2]^n\,\frac{(C'A |w|)^n}{(n!)^2}.
                                                                    \tag{A14}
$$
As $n!\ge(n/e)^n$, this is a geometric majorant for small enough $A$. It also proves that any two bounded holomorphic solutions agree after shrinking the strip and radius.

Finite iterates are holomorphic in $z,w,\ell$ away from the vertices, including with the varying endpoint, by segment integration of holomorphic functions. At the vertex boundedness and continuous limits permit the indicated evaluations, or one may first stop integrals short and pass by uniform convergence on compact parameter sets. The uniform series estimate on smaller strips then gives the solution of (A11), with termwise angular differentiation justified on an additional smaller strip. For the Taylor asymptotics use (A12)–(A14) with $C'A$ in the numerator replaced by $C''(|z|+|w|)$, which follows from the first bound in (A13). The tail then gains arbitrary powers as in (A6). For finitely many terms the uniform asymptotics follow by integration of the Taylor polynomials, substitution of the holomorphic $T$ and angular Cauchy bounds on the remainders. The same fixed final strip can be used for all Taylor orders, since for any finite number of differentiations the available strip gap can be divided among the steps.

### Continuation and preservation of graph data

On the overlap in $w$, the original $Y=\mathcal G[a]$ solves (A11) by subtracting its value at $(T(w,\ell),w)$ with (A10). In that subtraction the outer path may be deformed to the straight segment, since the old sector is convex and the integration near zero has a bounded integrand. The whole radial ray down to zero for $w$ stays in the overlap. By uniqueness of (A11),
$$
             a^+(w,\ell):=P(0,w,\ell)=a(w,\ell)
                           \quad(\arg w\in J\cap J').               \tag{A15}
$$
The new function $a^+$ on $J'$ is the required continuation. Its Taylor coefficients are identical to the old ones because the asymptotic expansions agree on an open overlap. In particular it tends to zero.

Subtracting the $z=0$ value in (A11) gives
$$
   P(z,w)=a(z)+a^+(w)+
                  \int_0^z\int_0^w\mathcal L(v,t)P(v,t)\,dt\,dv .
$$
Here again the outer path in the old sector was deformed, and $a(0)=0$ was used. Thus $P$ equals the Goursat solution on the product of the old and the new intervals for the continued data, by uniqueness of (A7). Its value at $z=T(w,\ell)$ is exactly zero by (A11), for all $w$ in the new interval. In particular, on the next overlap where both $w$ and $T(w,\ell)$ belong to the new sector, it supplies (A10) for the next transfer. The equality of the various Goursat solutions on their common products follows from the ordered integral formula (A7), since each individual ray stays in its interval.

## 7. One common radial turn

Take an integer $N_*$ sufficiently large that $2N_*\alpha>2\pi+2\beta+2\alpha$. Take $\epsilon>0$ so small that $N_*\epsilon<(\beta-\alpha)/2$. Use in succession the intervals of lifted arguments
$$
       J_j=(2j\alpha-\beta+j\epsilon,\ 
                         2j\alpha+\beta-j\epsilon),\quad
                         0\le j\le N_* .                            \tag{A16}
$$
All have width less than $\pi$ and greater than $2\alpha$. Consecutive overlaps are open. Reduce the common radius so that the argument error in (A8) is less than $\epsilon/2$. This guarantees the required sector inclusion at every transfer. All strip widths and radii can be chosen positive at the end since there are finitely many steps, with a fixed positive amount of total angular strip available for the Cauchy estimates. For example allocate an equal fraction of a smaller initial strip at each transfer, further dividing it for the estimates and uniqueness comparisons in that step. The upper bounds on radii may be arbitrarily small. No convergence of an infinite chain of shrinking domains is being used.

Patching (A15) gives one function $a$ on this finite portion of the logarithmic cover, with the same full Taylor asymptotics throughout. Nonconsecutive overlaps are consistent by the intermediate intervals. Use (A7) on its product of lifted sectors. In particular for $w$ of argument near $2\pi+\alpha$, the zero at $z=T(w,\ell)$ holds with the argument of $z$ near $2\pi-\alpha$. To check the labels, take $j$ for which $2j\alpha$ is nearest to $2\pi+\alpha$. The difference is at most $\alpha$, strictly smaller than the remaining half-width of $J_j$. Then $T(w,\ell)$ has the label in $J_{j-1}$ required by the transfer. No identification of different sheets has yet been made.

For $z,w$ with arguments in a neighborhood of $[-\alpha,\alpha]$ define $a^{[1]}$ by increasing its argument by $2\pi$, and likewise change **both** arguments of $Y$ by $2\pi$. Equation (A7) shows that this continued $Y$ is $\mathcal G[a^{[1]}]$, with the same single-valued coefficients in (A5). This is a common complex radial turn, not a rotation of the physical angle between the two boundary rays. In particular the new function still has zero graph data by the just-checked labels. Both functions have zero normal derivative on the exterior plane by symmetry of (A7) under exchange of $z,w$. The difference
$$
                   Y^\Delta=\mathcal G[a^{[1]}-a]
$$
has zero Taylor asymptotics of every order, uniformly on slightly smaller sectors and strip. In physical variables $z=s+i x,w=s-i x$ in the mixed wedge, $Y^\Delta/\sqrt{R+s}$ solves Helmholtz with both homogeneous face conditions. It extends smoothly to the edge with zero jets. Indeed the physical arguments have a fixed margin inside the final sectors. Cauchy circles of radii a small constant times $s$ in each of $z,w$ and a fixed angular strip margin yield all derivative bounds from the arbitrary power bounds. The finite-order lemma of §3 gives vanishing on an open subset of the wedge.

The two characteristic functions now agree on the product of their original common sector and its full-turn lift, in the following precise sense. The function $Y^\Delta$ is zero on physical points in an open set. The complex-linear change between $(s,x)$ and $(z,w)$ is invertible, so this is a uniqueness set for the holomorphic function there by the identity theorem in the real coordinates, followed by connected continuation in the product sectors and angular strip. Taking $w$ to zero gives $a^{[1]}=a$. The interval of arguments constructed contains a full turn and an overlap on which this equality holds. We may therefore regard $a$ as a single-valued bounded holomorphic function on a small punctured disk with a common angular strip. The singularity is removable, jointly with the angular variable, by the Cauchy integral on a fixed smaller circle.

Equation (A7) then gives a holomorphic solution in an ordinary bidisk by the same factorial estimate. It is symmetric in $z,w$ and agrees with the physical field times $\sqrt{R+s}$ in the original wedge. Dividing by the analytic factor gives a Helmholtz continuation on a real neighborhood of the rim, even in $x$. It agrees with the given $W$ throughout the connected part of this neighborhood below the plane by interior continuation from the wedge. Thus $W_x(0^-,u)=0$ on an interior collar of the disk. The jump computation after (A2) gives $h=0$ there. By real analyticity inside the connected disk $h=0$ throughout. Finally (A1) would give $W=p$, contradicting (A2). This proves the assertion.

## 8. Physical range and limitations

The proof used no values of the true graph for $s<0$ in the holomorphic inversion (A8). The zero graph identity was obtained exclusively on the annular side with $s>0$ and transferred there on the common radial cover. The assumed regularity of the trace and density on the **inner disk** must still come from the actual positive wall and its field, or from a separate proof. A general $L^2$ source from a formal one-room solve need not have this property. Likewise no equality of the two physical fields in the bounded common component has been used.

The conclusion applies to the mirror-lens geometry once its single-layer reduction is justified and its negative graph is analytic to the inner circle. This excludes a family of exact mirror matches allowing arbitrary smooth positive closing walls. It does not exclude arbitrary smooth negative annuli, or give any conclusion about general three-dimensional CB beyond this geometry.
