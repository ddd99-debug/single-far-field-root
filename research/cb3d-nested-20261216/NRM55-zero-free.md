# NRM55-1. The actual outgoing residual has a zero-free end

For a genuine single axial body $D$ in the problem, let $H=U-p$. Then
\[
                  H(X)\ne0\quad\text{for all sufficiently large }|X|.
                                                                    \tag{1}
\]
In fact there are $C>0$ and an integer $N$ depending on the actual field with $|H(X)|\ge C|X|^{-N}$ there, with no exceptional angles. No assumption concerning interior vortices or pressure zeros is made.

The essential physical inputs are a purely outgoing $H$, a nonzero trace $H=-p$ everywhere on the enclosing complete wall, and connectedness of the material. The argument also works for an outgoing axial Helmholtz field nonvanishing on one connected enclosing boundary as above, handling either polar zero as in the backward-pole calculation below. In the actual case the forward coefficient is nonzero. A smooth additional incident wave need not be outgoing after subtraction of the designated $p$.

## 1. All possible far zeros of a pure outgoing field

Use a fixed origin on the axis, $R$ the distance from it, $v=1/R$, $\vartheta$ the polar angle, $\mu=\cos\vartheta$. We take the origin in the plane $d\cdot X=0$ and $d=e_z$. Outside a large ball
\[
         H=\frac{e^{ikR}}R Q(v,\mu),\qquad Q(0,\mu)=f(\mu).
\]
The profile is analytic near the closed real segment $v=0$, with a local holomorphic extension in the two variables. This follows from the outgoing compact-layer representation by expanding the kernel after removal of $e^{ikR}/R$, including at the poles by rotational invariance and even transverse radius. Rellich and the nonzero trace give $f\not\equiv0$. At the forward pole $\Im f(1)=k\int|f|^2d\omega/(4\pi)>0$ by the optical identity. The coefficient recursion for $Q=\sum_{j\ge0} v^j Q_j$ is
\[
      (2ik)(j+1) Q_{j+1}
                 =(\Delta_{\mathbb S^2}+j(j+1))Q_j
\]
by direct substitution. We give the local root information, extending the leading layers used in NQS31-02.

There are only finitely many zeros of $f$ on the closed angle interval. Near an interior one $\vartheta_0$ of order $d_0\ge1$ write $u=\vartheta-\vartheta_0$. The weight-$d_0$ initial part with weights 1 for $u$ and 2 for $v$ is a nonzero constant times
\[
    P_{d_0}(u,v)=
        \sum_{2j\le d_0}
       \frac{d_0!}{(2ik)^j j!(d_0-2j)!}u^{d_0-2j}v^j .
\]
Indeed each recurrence differentiates twice in $u$ at top order. Setting $v=h^2,\ u=h z$ and removing $h^{d_0}$ gives an analytic function of $(h,z)$ near each bounded $z$ at $h=0$. The zeros of $P_{d_0}(z,1)$ are simple and lie on $\sqrt{i/k}\,\mathbb R$, with zero among them if and only if $d_0$ is odd. To see this, the generating function in degree is $\exp(zX+X^2/(2ik))$, reducing by scaling to the probabilists' Hermite polynomials. The Rodrigues formula and integration by parts give orthogonality against lower degrees with the strictly positive Gaussian weight. The product of the real sign-change factors would contradict this orthogonality if their number were smaller than the degree. This proves the claimed simplicity and locations.

By the analytic implicit function theorem, for small positive $v$ the nearby angular roots are
\[
             u=h z_j(h),\qquad z_j(0)\text{ a root of }P_{d_0}(z,1).
\]
These are all of them in a fixed small complex neighborhood of $u=0$, counting multiplicity, by the argument principle on a small fixed circle at $v=0$ and continuity. Each nonzero leading root stays off the real $u$ line. In the odd case the exceptional root $g(v)=h z_0(h)$ is analytic in $v$ with $g(0)=0$, since uniqueness of the branch near $z=0$ makes $h z_0(h)$ invariant under $h\mapsto-h$. Either $\Im g(v)$ vanishes identically for real $v$ near zero, or it has a nonzero leading real power of $v$ and is nonzero for all sufficiently small $v>0$. In the first case this angular zero gives one real analytic outgoing arc of common zeros at all large radii. There is at most one such arc per interior angle.

If $f$ has order $d_0$ at $\mu=-1$, put $q=1+\mu$. The degree-$d_0$ ordinary homogeneous part in $(q,v)$ is a nonzero constant times
\[
      \frac{d_0!v^{d_0}}{(ik)^{d_0}}L_{d_0}(-ikq/v),\qquad
      L_{d_0}(w)=\sum_{j=0}^{d_0}\binom{d_0}j\frac{(-w)^j}{j!}.
\]
Indeed the leading lowering action of $\Delta_{\mathbb S^2}$ on $q^j$ is $2j^2 q^{j-1}$. The zeros of $L_{d_0}$ are simple positive real numbers by the Rodrigues formula $e^w(d/dw)^{d_0}(w^{d_0}e^{-w})/d_0!$ and the same sign-change argument on the positive half-line with weight $e^{-w}$. Thus no polar angular root is real at small $v>0$. More precisely each root in $q$ equals $i b_j v+O(v^2)$ with $b_j>0$, by the same analytic argument in $q/v$.

The factorizations just used have analytic units bounded above and below uniformly on smaller neighborhoods, also as $v\to0$. For example group all roots in the small circle in the angular variable, divide out the corresponding monic polynomial and evaluate the quotient by Cauchy's formula from that circle. The grouped polynomial is analytic in $v$ by permutation of the root branches, and the quotient at $v=0$ is a unit. Consequently, unless some real outgoing arc exists, the profile has a uniform power lower bound. The paired nonzero Hermite directions give factors bounded below by $c\sqrt v$, a nonreal exceptional root by $c v^j$ for some positive integer $j$, and each polar factor by $cv$. It remains to exclude an actual outgoing arc.

## 2. A real separation argument using the enclosing wall

The compact part of the meridian zero set of $H$ stays away from $\partial D$ because $H=-p$ there. At a positive-radius zero choose a real scalar projection of the Helmholtz field of least nonzero Taylor order. Its leading term is a real homogeneous harmonic polynomial for the two-dimensional principal part, with simple angular zeros. In signed real polar charts, division by the leading radial power and the analytic implicit function theorem give finitely many smooth nodal arcs passing through this point. Opposite directions of each line continue one another by the signed radial parameter. Restrict the other scalar component to each arc. It either vanishes identically there or has no other zero sufficiently close to the chosen point. Thus common arcs have even total local degree, and common isolated points cannot terminate an arc. At a free axis zero use the signed meridian and the rotationally invariant three-dimensional harmonic leading polynomial. Its Legendre angular zeros are simple at interior polar angles and it does not vanish in the axial direction. Both assertions follow from the Legendre equation and uniqueness, including the endpoint Taylor recursion for a polynomial. This gives the same finite local picture in the half-plane with axis endpoints allowed. An open free-axis interval cannot be all zeros by this argument at any of its points.

Truncate the half-plane by a large half-circle on which the only zeros are the putative analytic outward arcs of §1, each transverse to the circle. In this compact truncation the common arcs form a finite graph, ignoring isolated zeros, with ordinary positive-radius interior vertices of even degree. Indeed the local descriptions just proved give finitely many arcs and no other branch points in a sufficiently small neighborhood of each point, and finitely many such neighborhoods cover the compact zero set. Each incident arc at the free axis may be regarded as having a separate terminal vertex. The outer circle vertices have degree one. If an outer arc exists, in the component of one such vertex there must be another terminal by the even sum of the degrees. Take a simple graph path between them, ending when it first reaches another terminal. It joins two outer circle points or an outer point and an axis point. Its interior has positive radius and meets no boundary of the closed half-disk. Extend the far portions to any larger truncation using the graphs from §1.

The path is a crosscut of that half-disk, so it separates the disk into two sides. For every sufficiently large truncation both sides have an arc of the outer semicircle of angular length bounded below by a positive number uniformly in radius. For an axis terminal this uses the nonpolar limiting angle of the other end; for two outer terminals it uses their distinct limiting angles. The projection of the closed material to the half-plane is connected, disjoint from the crosscut and inside every such large disk. It lies on just one side. Because the material is rotationally invariant, the other side is entirely in the free field, including up to any part of the axis that it meets. The crosscut may be piecewise smooth with vertices; one may integrate by removing tiny disks at its finitely many corners first.

Use the actual conserved current $\Im(\bar H\nabla H)$ on the side without material. In meridian area the divergence-free vector is $\rho\Im(\bar H\nabla H)$. It has zero flux across the crosscut because $H=0$ there, and zero flux on the axis by regularity. Thus the flux through the corresponding outer arc is zero. But on this arc the true outgoing expansion gives the flux, without the azimuthal constant, as
\[
        k\int_{\rm arc}|f(\cos\vartheta)|^2\sin\vartheta\,d\vartheta
                     +O(R^{-1}).
\]
The integral has a strictly positive lower bound on either side for all sufficiently large $R$, since the analytic nontrivial $f$ cannot vanish on an interval. This is a contradiction. No real arc from §1 is possible, proving (1) and the stated finite power bound.

The argument excludes unbounded real common zeros of the outgoing residual even when the inner body is toroidal. It does not exclude bounded common zeros or the complete zero walls of $U$ itself. The replacement of $H$ by a residual carrying both spherical signs would invalidate the first expansion and the positive outgoing flux on every open outer arc.