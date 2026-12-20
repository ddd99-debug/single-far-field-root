# Author stress test of B-one-odd-twist

Informal calculation, no verification service. I use [fold.md](fold.md), equation (60), for the two physical jets and [roots-parity.md](roots-parity.md) for the finite zonal conclusion. I found no contradiction in the proposed local argument. A one-sided Taylor step is needed when the equatorial projection of a nearby seam point falls inside the material. It is supplied below. Section 6 strengthens the test to exclude an infinitely flat leading phase and hence any nonzero twist accumulating at an equatorial seam point. A genuinely untwisted arc with finite-order phase variation remains open.

## 1. Which odd field is physically accessible?

Use $k=1,\ d=e_3$, cylindrical coordinates $(\rho,\phi,z)$ and the axial half-turn $R$. Write $A$ for a smooth positive radial graph, $B=RA$ for its distinct mate, $U=U_A=e^{iz}+v$. Assume equal full far fields and exactly one regular angular crossing circle, with the graph difference changing sign transversely. Suppose the part of the far field odd under central inversion has only degree $\ell$ with $\ell$ odd. We allow every inversion-even degree without any truncation. By covariance and the match the full far field is $R$-even. Thus if $M(\rho,\phi,z)=(\rho,\phi,-z)$, the $M$-odd part of the far field is exactly its inversion-odd part, because $M=R\circ(-I)$.

Compare $U(X)$ and $U(MX)$ only in $G_A\cap G_{MA}$. This intersection is connected by escape along each radial ray. Outside a large ball their odd difference divided by two equals
\[
                      i\sin z+h_\ell^{(1)}(r)Y(\omega),
\]
where $Y$ is the degree-$\ell$ harmonic determined by the odd far field, with the outgoing radial normalization absorbed. Outgoing uniqueness followed by continuation gives equality throughout the intersection, which excludes the origin. Every equatorial ray with $\rho>a(\phi,0)$ lies inside that open region, with $a(\phi,0)$ the radius of $A$ on the equator. Differentiating there gives
\[
 U_z(\rho,\phi,0)=H_0(\rho,\phi)
          :=i+C(\rho)\psi(\phi),\qquad
 C(\rho)=h_\ell^{(1)}(\rho)/\rho,\quad
 \psi(\phi)=\partial_\tau Y(\tau,\phi)|_{\tau=0},\quad \tau=z/r .
\]
The identity holds also for every equatorial derivative in the limit to the equatorial wall. No series for the unknown even tail is used. The two physical fields on $G_A,G_B$ agree on their common exterior by the original equality. Their smooth one-sided jets coincide at the exposed seam by taking limits in the common wedge. This gives zero trace jets for both smooth faces.

## 2. Normalization and the critical radius

Let $P$ be an equatorial seam point of nonzero twist. In this note twist is the normal-plane angular velocity of the two edge rays in the convention of fold.md. Write $R_*$ for the cylindrical radius of $P$ and $\phi_*$ for its azimuth. Use orthonormal Cartesian displacements $(x,y,z)$ at $P$ with $x$ radial and $y$ in the direction of increasing azimuth. The gradient of the common jet vanishes because it is normal to two distinct tangent planes. Hence
\[
                  C(R_*)\psi(\phi_*)=-i .
\]
The Wronskian of $j_\ell$ and $y_\ell$ is $\rho^{-2}$, so $\Im(C'/C)>0$ at every positive $\rho$. In particular $C,C'$ are nonzero. Normalize by the fixed, generally complex number
\[
 \lambda=\frac{1}{C'(R_*)\psi(\phi_*)},\qquad
 H=\lambda H_0,\quad F=\Re(\lambda U),\quad G=\Im(\lambda U).
\]
At $P$, $H=0$, $H_\rho=1$, and $H-\lambda i=C/C'$ has nonzero imaginary part. The normalized mixed Hessian entry $F_{xz}=1$ forces a nonzero quadratic. A homogeneous quadratic vanishing on both tangent planes is a multiple of their two linear forms. Harmonicity makes their normals orthogonal. The imaginary quadratic vanishes because $G_{xz}=0$. On a neighborhood along the seam the real quadratic remains nonzero, so the right-angle geometry persists. Also
\[
                               F_{xx}\ne0 .
\]
Indeed the radial direction is transverse to both graphs, so both linear forms are nonzero on that direction.

At an arc of nonzero twist, equation (60) of fold.md applied to the weak projection $G$ precludes a first transverse coefficient of degree two anywhere on a sufficiently small connected arc. Otherwise the homogeneous scalar transport equation would make it nonzero at $P$ too. All transverse coefficients through order three therefore vanish identically on that arc, since the first nonzero transverse degree is even. This also gives zero **full** derivatives of $G$ of order at most three throughout the arc. The nonzero real plane projection at infinity ensures $G$ itself is not identically zero. For this application one only needs the degree-two transport equation and the harmonicity of a degree-three first transverse jet, which cannot vanish on both perpendicular rays without being zero.

Put $L=\ell(\ell+1)$ and $D(\rho)=1-(L-2)/\rho^2$. The exact equation for $C$ is
\[
             C''+4C'/\rho+D C=0 .
\]
Consequently
\[
 H_{\rho\rho}(P)=-4/R_*-D(R_*)\, C(R_*)/C'(R_*) .
\]
Its imaginary part is zero by the third-order vanishing. This forces $R_*^2=L-2$ and excludes $\ell=1$ already. Also $H_\phi(P)$ and $H_{\rho\phi}(P)$ are real and proportional to the same $\lambda\psi'(\phi_*)$ by $C,C'$ respectively. Their nonreal ratio unless both vanish implies $\psi'(\phi_*)=0$. Differentiating the radial equation again yields
\[
 H_{\rho\rho\rho}(P)=20/R_*^2-(2/R_*)\,C(R_*)/C'(R_*).
\]
Its nonzero imaginary part shows $G_{xxxz}(P)\ne0$. This proves that the weak order is exactly four here and avoids any inference of full weak fourth order from the order-two transport alone.

## 3. The normal forms and the derivative with one angular factor

Let $\eta=\eta_x x+\eta_y y+z$ be a complex normal-plane linear coordinate with null coefficient vector, $\eta_x^2+\eta_y^2+1=0$. One obtains it by taking the two real orthonormal normal coordinates as real and imaginary parts and dividing by the original $z$ coefficient. The latter is nonzero because $F_{xz}=1$. The leading homogeneous terms are
\[
              F_2=\Re(c\eta^2),\qquad G_4=b\,\Im(c^2\eta^4),
                 \qquad b\in\mathbb R\setminus\{0\}.
\]
The second formula follows because $G_4$ is a harmonic polynomial in the normal plane vanishing on the same two perpendicular rays as $F_2$. It has no tangent factor by the full lower-order vanishing along the arc. The first formula gives
\[
          \Re(c\eta_x)=1/2,\quad
          \Re(c\eta_y)=0,\quad
          2\Re(c\eta_x^2)=F_{xx}\ne0.
\]
The middle identity uses $H_\phi(P)=0$. Since $\psi'(\phi_*)=0$, one has $H_{\rho\rho\phi}(P)=0$ as well. In its imaginary part all lower-order Cartesian corrections vanish, so $R_*G_{xxyz}(P)=0$. Directly from the fourth-order term,
\[
 G_{xxyz}=24b\,\Im\big((c\eta_x^2)(c\eta_y)\big)
         =24b\,\Re(c\eta_x^2)\Im(c\eta_y).
\]
This forces $\eta_y=0$. The seam tangent is azimuthal. Conjugating $\eta,c$ and changing the sign of $b$ if needed, take $\eta=z+ix$. There is a real nonzero $A_*$ with
\[
     c=-A_*-i/2,\qquad F_2=A_*(x^2-z^2)+xz ,
\]
and the exact derivatives are
\[
        G_{xxxz}=-24 b(A_*^2-1/4),\qquad
        G_{xxzz}=-24 b A_* .
\]
In particular $A_*^2=1/4$ is excluded by the computed $H_{\rho\rho\rho}$, and $A_*=0$ is excluded by radial transversality.

## 4. Taylor transfer from a neighboring seam point

Assume there is a sequence of seam points $P_s=(\rho_s,\phi_s,t)$ approaching $P$ with $t\ne0$. The subscript is a label, not a derivative. Put $\delta=\rho_s-R_*$. No smooth parametrization by $t$ is needed, and $t$ could be flat in arclength.

The projected equatorial point $Q_s=(\rho_s,\phi_s,0)$ need not be in $G_A$. Take any local smooth extension of $U_A$ from the closure of its own exterior near $P$ for Taylor calculation. It need not solve the equation inside. Denote the extension by $\widetilde U$. The wall condition at $P_s$ and the smooth radial graph give
\[
                       |\rho_s-a(\phi_s,0)|=O(|t|),
\]
since the spherical latitude of $P_s$ is $O(t)$, its Euclidean radius differs from $\rho_s$ by $O(t^2)$, and its azimuth is unchanged by projection. The smooth function
\[
       \partial_z\widetilde U(\rho,\phi,0)-H_0(\rho,\phi)
\]
and all its equatorial derivatives vanish for $\rho>a(\phi,0)$ and hence at the endpoint. Taylor expansion in $\rho$ from that endpoint shows that at $Q_s$ the difference and every fixed finite set of its equatorial derivatives are $O(|t|^M)$ for every prescribed integer $M$. The constants are uniform on a short compact arc. This justifies the use of $H$ below without assigning a physical solution to the interior of $A$.

Expand vertically from $P_s$ to $Q_s$ with $\rho,\phi$ fixed. Since near $P$ the gradient of the real field vanishes all along the seam and $F_{zz}(P)=-2A_*$, while all weak derivatives through degree three vanish on the arc, one gets
\[
 \begin{split}
   \Re H(\rho_s,\phi_s)&=2A_*t+o(|t|),\\
   \Im H(\rho_s,\phi_s)&=O(|t|^3),\qquad
   \Im H_\rho(\rho_s,\phi_s)=O(|t|^2),\\
   \Im H_{\rho\rho}(\rho_s,\phi_s)
                       &=-G_{xxzz}(P)t+o(|t|).
 \end{split}                                                     \tag{1}
\]
Here the two radial differentiations at azimuth $\phi_s$ tend to the two $x$ differentiations at $P$. The vertical Taylor remainder controls all these errors even if $\phi_s-\phi_*$ is much larger than $t$.

The analytic expression for $H$ satisfies everywhere near $(R_*,\phi_*)$
\[
 H_{\rho\rho}+4H_\rho/\rho+D(\rho)(H-\lambda i)=0 .
\]
The coefficient $\Im(H-\lambda i)$ stays bounded away from zero there. Taking imaginary parts at $Q_s$ proves $D(\rho_s)=O(|t|)$ by (1), whence $\delta=O(|t|)$ since $D'(R_*)=2/R_*$. Put $\Delta\psi=\psi(\phi_s)-\psi(\phi_*)$. The full complex expression for $H$, the estimates $H(Q_s)=O(|t|)$ and $\delta=O(|t|)$ first give $\Delta\psi=O(|t|)$. Expanding in radius, using $H_\rho(P)=1$ and $\Im H_{\rho\rho}(P)=0$, gives
\[
   \Im\big(\lambda C(R_*)\Delta\psi\big)=O(|t|^2),\qquad
   \Im\big(\lambda C'(R_*)\Delta\psi\big)=O(|t|^2).
\]
These two real forms are independent by the Wronskian. Thus $\Delta\psi=O(|t|^2)$, without any assumption on the contact order of the seam with the equator. A further radial expansion now yields
\[
       \Re H(Q_s)=\delta+O(|t|^2),\qquad
       \Im H_{\rho\rho}(Q_s)=G_{xxxz}(P)\delta+O(|t|^2).
\]
Together with (1) this requires
\[
 \frac{\delta}{t}\longrightarrow 2A_*,
 \qquad
 \frac{\delta}{t}\longrightarrow
      -\frac{G_{xxzz}}{G_{xxxz}}=-\frac{A_*}{A_*^2-1/4}.
\]
Equality would give $2A_*^2=-1/2$ because $A_*\ne0$. This proves there can be no such sequence. The seam is locally contained in the equator.

## 5. Why a local equatorial arc suffices

All sufficiently close seam points now have $z=0$. On this arc the same fixed weak projection has all derivatives through order three zero. Also $\Im(H-\lambda i)$ is still bounded away from zero. The imaginary radial equation forces $D(\rho)=0$ at every seam point there, so $\rho=R_*$ throughout the arc. Since the tangent at $P$ is azimuthal, the arc covers an open azimuth interval. The equation $i+C(R_*)\psi(\phi)=0$ makes $\psi$ constant on that interval and then everywhere by trigonometric analyticity.

The angular harmonic $Y$ is $R$-even and inversion-odd, hence odd under $M$. Its equatorial value is zero, and its equatorial normal derivative is the constant $\psi$. For any rotation about the incident axis the difference between $Y$ and its rotated copy has zero Cauchy data on the equator, so vanishes by harmonic continuation for the spherical eigenvalue equation. This proves zonality of the entire degree, not just the equatorial derivative. The full far field's odd part is a single finite zonal degree, contrary to [roots-parity.md](roots-parity.md). The equatorial asymmetry hypothesis there is automatic here. Otherwise the unique regular zero circle of the angular graph difference would contain the whole equator, making it the equator, whereas it also contains the two axial poles fixed by $R$.

**Scope and residual possibility.** No nonzero twist at even one equatorial seam point is compatible with this single odd degree. The proof in fact uses only the vanishing of the fixed weak projection through order three along a neighborhood of that point after the normalization in §2. In particular it also excludes a constant leading phase on such a neighborhood even if twist vanishes. If the leading phase varies, equation (60) for the two degree-two amplitudes gives $\omega(s)(A_1A_2'-A_2A_1')=0$. The equation for degree two is obtained by the same coefficient comparison even at zeros of $\omega$, without division by it. On an interval with nonzero real leading amplitude $A_1$, a nonconstant smooth ratio $A_2/A_1$ has derivative nonzero on some open subinterval, which must be twist-free. Therefore at each equatorial seam point of a surviving single-odd-degree match there must be open twist-free subintervals in every neighborhood, with varying leading phase. Pointwise vanishing of the twist alone need not imply this structure for a general geometry. The current calculation does not exclude the surviving alternative.

## 6. Further stress test at an arbitrarily flat leading phase

In fact there is a stronger necessary condition. Write $s$ for signed seam arclength with $s=0$ at an equatorial point and normalize by the same constant $\lambda$ as in §2. This still gives $F_{xz}=1$, a rank-two harmonic real Hessian, and zero imaginary Hessian at $s=0$, without assuming nonzero twist. Choose a smooth oriented normal frame along the edge using its two perpendicular face rays. Let $A_1(s),A_2(s)$ be the real and weak coefficients of the leading transverse harmonic $r^2\sin(2\theta)$. Near zero $A_1\ne0$, and $A_2(0)=0$. Call a smooth coefficient flat if all of its arclength derivatives, including order zero, vanish at zero.

Suppose $A_2/A_1$ is flat at zero. The full Hessian of $G$ along the seam then has flat entries since it is determined by $A_2$ and this smooth frame. Its derivative along the seam shows that the third derivative tensor with one tangent contraction is flat. All the other third derivatives are flat as well. To see this, work on the fixed Euclidean normal plane at each edge point. The cubic homogeneous polynomial restricted to that plane has flat Laplacian by the differentiated Helmholtz equation, the zero gradient, and the already controlled tangent contractions. Its two boundary values on the unit tangent rays are flat by the zero trace on the two wall curves and the flat Hessian. In two variables a homogeneous cubic is determined by its linear Laplacian and these two numbers. Indeed a harmonic cubic vanishing on the two orthogonal rays is zero. The inversion is in fixed orthonormal coordinates and preserves flatness. This proves the assertion for the full tensor. Differentiating the flat third derivative along the seam now shows that $G_4$ at $P$ has no tangent variable.

All pointwise calculations in §§2–3 therefore hold at $P$. In particular the tangent is azimuthal, $\phi'(0)\ne0$, and $R_*^2=L-2$. In §4 the quantities on the right side of (1) need only be augmented by errors flat in $s$, by the same Taylor transfer and the flat weak jets just proved. If the seam height $t(s)$ has a first nonzero derivative of finite order, each such flat error is smaller than every power of $|t(s)|$. The incompatible slope argument is unchanged. If instead $t(s)$ is flat, then $H(Q_s),\Im H_\rho(Q_s),\Im H_{\rho\rho}(Q_s)$ are flat in $s$. In fact each vertical transfer differs from its seam value by $O(|t|)$, and the corresponding values at the seam are zero or flat. The radial equation makes $D(\rho_s)$ flat and consequently $\rho_s-R_*$ flat. From $H(Q_s)=\lambda(i+C(\rho_s)\psi(\phi_s))$ it follows that $\psi(\phi_s)-\psi(\phi_*)$ is flat. The smooth coordinate $\phi$ has nonzero derivative at $s=0$, so the analytic function $\psi$ is constant. Section 5 again gives a contradiction.

It follows that **the phase ratio at every equatorial seam point must have a nonzero derivative of some finite positive order**. Its first derivative is consequently nonzero on both punctured sides of a sufficiently short arc. Equation (60) for the two coefficients then gives identically zero twist on that whole arc by continuity. Thus a nonzero twist accumulating at even one equatorial seam point also excludes a match. The unexcluded case must be genuinely untwisted on an open arc with a finite-order phase change. These conclusions still assume the specified one-degree odd far field and the one regular radial seam.
