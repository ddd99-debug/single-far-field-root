# NSH. A quadratic multiplier for the surviving scalar carrier and a rigidity of the local twist

This is a local separation result and an obstruction to extending the double orthogonality. It does not decide the outgoing intersection in N104. Normalize the direction to $d=e_z$ and choose transverse coordinates centered on the axis. Use the notation $D=-i\nabla,\ L=\sigma\cdot D$, with the Hermitian Pauli matrices. Scalar and spinor test spaces consist of all smooth solutions on the closed shell $\overline\Omega$ with the standard three-dimensional volume pairing. Write $H=-\Delta-k^2$ and $E$ for the full scalar Dirichlet eigenspace at $k^2$. The material normals are used on both banks.

## 1. Lower-component shifted separation, including a nonzero interior residue

For **every** $\phi\in E$,
\[
 e^{-2ikz}\phi e_2\perp\{h:Lh=kh\}\quad\Longrightarrow\quad\phi=0.       \tag{1}
\]
This assertion does not even need axial symmetry. It uses both complementary regions in testing. In particular the residue in the inner body may carry a nonzero longitudinal phase, which prevents the use of the ordinary isotropic dilation without adjustment.

As in N103, set
\[
 f=e^{-2ikz}\phi^0,\qquad\psi=\Phi_k^+*f,\qquad G=e^{ikz}\psi ,
\]
using zero extension $\phi^0$. The adjoints of the outgoing pole tests are the incoming Dirac kernels based outside the closed shell. More precisely $(L+k)\Phi_k^-(\cdot-y)$ applied to either constant spinor solves $Lh=kh$ in a neighborhood of the closed shell for a pole $y$ in either open complement. Hermitian adjunction and reversal of variables then give $(L+k)(\psi e_2)=0$ in both complements. In coordinates this implies
\[
               G_z=2ikG,\qquad (\partial_x-i\partial_y)G=0 .             \tag{2}
\]
The first equation implies $G=0$ for $z$ above a large ball by decay of $\psi$. Exterior continuation gives zero everywhere outside $\overline B$. In $A$ a nonzero function of the form $e^{2ikz}$ times a transverse antiholomorphic function is allowed locally. In particular it is transversely harmonic. By the zero trace $\phi^0\in H^1$ and local elliptic regularity, $G\in H^3$ with compact support. The conjugated distributional equation from N103 is
\[
 \big(\Delta^2+4k^2\partial_z^2\big)G=e^{-ikz} H\phi^0,                  \tag{3}
\]
a surface measure on both complete banks, because $\phi$ vanishes there.

Dilate all real coordinates by $2k$ and in this paragraph write $x=(x_1,x_2,x_3)$ for the resulting coordinates. Then $P(D)=\Delta^2+\partial_{x_3}^2$ has symbol
\[
 r=\xi_1^2+\xi_2^2,\quad t=\xi_3,\quad s=r+t^2,\quad P=s^2-t^2.
\]
The right side of the rescaled equation is still a surface distribution of order zero, and (2) on $A$ gives $(D_3-1)G=0$ and $(D_1^2+D_2^2)G=0$. Take the multiplier
\[
 v(\xi)=((1-t)\xi_1,(1-t)\xi_2,t(1-t)),\quad
 Q(\xi)=\tfrac12 r+\tfrac14(t-1)^2,\qquad
 YG=i\sum_{j=1}^3 x_j v_j(D)G+Q(D)G .
\]
It annihilates every interior residue in (2) and the exterior zero. Since $YG\in H^1$, the two wall traces vanish. With the Fourier transform using the negative exponential, the transform of $Y$ is $-\operatorname{div}_\xi(v\,\cdot)+Q$. Therefore
\[
 0=2\operatorname{Re}\langle YG,P(D)G\rangle
  =\int_{\mathbb R^3} R(\xi)|\widehat G(\xi)|^2\,\frac{d\xi}{(2\pi)^3},
 \quad R=v\cdot\nabla P-(\operatorname{div}v)P+2QP .
\]
For compactly supported smooth fields this follows by a single real integration by parts. Approximation in $H^3$ with a fixed compact support bound passes to the $H^1,H^{-1}$ pairing and the order-six polynomial integral. In particular no unproved second-derivative trace of a merely $H^2$ function is taken.

Here $\operatorname{div}v=3-4t$. Direct expansion gives
\[
 R=r^3+\Big(\tfrac32-t+\tfrac52 t^2\Big)r^2
       +2t^2(t^2-t+1)r+\tfrac12(t^2+1)t^2(t-1)^2 .
\]
All terms are nonnegative and the first one suffices off the frequency axis. Plancherel gives $G=0$, hence $\phi=0$. This proves (1).

## 2. Upper-component companion in angular order zero

On an axial shell, for $\phi\in E$ of angular order zero one also has
\[
 e^{-2ikz}\phi e_1\perp\{h:Lh=kh\}\quad\Longrightarrow\quad\phi=0.
\]
In the preceding construction with $e_1$ the conditions on the two complements are instead $G_z=0$ and $(\partial_x+i\partial_y)G=0$. The convolution and the shift preserve order zero about the selected axis. Off the axis the latter differential condition is thus $G_\rho=0$. Therefore $G$ is constant on $A$, even on a torus, and vanishes on the exterior by the same decay argument. In the original unscaled coordinates take $YG=x\cdot\nabla G$. Its traces vanish. Now
\[
 \operatorname{Re}\langle YG,(\Delta^2+4k^2\partial_z^2)G\rangle
   =\int\Big(\tfrac12|\xi|^4+2k^2\xi_z^2\Big)
        |\widehat G(\xi)|^2\,\frac{d\xi}{(2\pi)^3}
\]
by the ordinary dilation commutator, so the same conclusion follows. These statements also hold in any rotated coordinate frame with the corresponding spin projections.

## 3. The prescribed twist is isolated and has an injective real derivative

Suppose $\phi$ is an axial Dirichlet shell mode and put $g_\phi=(L+k)(\phi e_2)$. For $\beta\in\mathbb R^3$ define
\[
 \mathcal F_\beta(\phi)(h)=\int_\Omega h^* e^{-2i\beta\cdot x}g_\phi\,dx,
 \qquad Lh=kh .
\]
For $\phi\ne0$ the only point on $|\beta|=k$ where this vanishes for every test is $\beta=kd$. Moreover the differential at $kd$ is injective as a map of **real** direction changes into the test dual, uniformly over the unit sphere of the full axial eigenspace. The tests here are mathematical pairings, not changes of the physical input.

In fact the zero trace of $\phi$ gives the exact identity
\[
 \mathcal F_\beta(\phi)(h)=
  2\int_\Omega h^* e^{-2i\beta\cdot x}(k I+\sigma\cdot\beta)\phi e_2\,dx.    \tag{4}
\]
This follows by subtracting $(L-k)(e^{-2i\beta\cdot x}\phi e_2)$ under the pairing. At $kd$ the coefficient kills $e_2$. At $-kd$ it is $2k e_2$ before the initial factor two, and $e_2$ is the **upper** spin along $-d$. Section 2 in this reversed frame proves exclusion.

For a nonaxial $\beta$, test by $h(x)=e^{ik\theta\cdot x}\chi$ with $\sigma\cdot\theta\,\chi=\chi$. If $\mathcal F_\beta(\phi)=0$, then the Fourier transform of $\phi^0$ vanishes on the sphere $2\beta+kS^2$ apart from at most one direction. Indeed the fixed nonzero vector $(kI+\sigma\cdot\beta)e_2$ cannot be annihilated by the positive projection for two distinct unit directions, since $\sigma\cdot(\theta_1-\theta_2)$ is invertible. Continuity fills the missing point. Axial symmetry gives vanishing on all rotations of this sphere about $d$. Their union contains an open set: at a point whose normal has nonzero dot product with $d\times\beta$ the rotating family has rank three. Analyticity of the Fourier transform and injectivity then give $\phi=0$. This nonaxial argument works off the prescribed radius as well.

Differentiating (4) at $kd$ in the real direction $a$ leaves exactly
\[
 2\int_\Omega h^* e^{-2ikz}\phi\big((a_x-i a_y)e_1-a_z e_2\big)\,dx .      \tag{5}
\]
The two summands lie in distinct spin rotation sectors: their constant spins have azimuthal orders $(0,1)$ and $(-1,0)$ for the test entries. Orthogonal projection onto either sector preserves smooth solutions because rotations about the axis commute with the Weyl equation and preserve the domain. Hence either nonzero coefficient in (5) contradicts Sections 1–2 if the differential vanishes on all tests. At least one is nonzero for real $a\ne0$. A complex transverse null direction would require separate treatment; there is no assertion of injectivity on all complex $a$.

Both unit spheres (real direction changes and the complex axial eigenspace) are compact. The open sets where a given smooth test detects the derivative cover their product, giving a finite subcover and a positive minimum of the maximum of the absolute pairings for this family. Taylor expansion on the bounded shell then gives a fixed lower bound $c|\beta-kd|\,\|\phi\|_{L^2}$ for the largest pairing near $kd$. Away from this point on $|\beta|=k$ the preceding argument and another compact subcover give the same estimate, after enlarging the finite test family and reducing $c$. None of this uses an eigenvalue simplicity hypothesis.

## 4. One-bank tilted tests admit at most one extra nonaxial latitude

Keep $|\beta|=k$. Replace the tests in Section 3 by smooth **outgoing** $Lh=kh$ on the entire exterior of $A$ only. For any fixed nonzero complex axial shell mode $\phi$ there is at most one value of $\beta_z$ in $(-k,k)$ for which all these restricted pairings vanish. If $\phi$ has constant complex phase times a real field, the only possible such additional latitude is $\beta_z=0$. No upper bound on shell multiplicity is used. The azimuthal symmetry is applied to the full three-dimensional fields, without discarding nonzero angular orders of the shifted source.

### Interior carrier after a tilt

Rotate about the axis so $\beta=(b,0,a)$, $b>0$. Put $c=(kI+\sigma\cdot\beta)e_2$. This is a nonzero positive spinor for $\sigma\cdot\beta$ with eigenvalue $k$. By (4) the one-bank condition implies
\[
      (L+k)(\psi c)=0\ \text{in }A,\qquad
      \psi=\Phi_k^-*(e^{-2i\beta\cdot x}\phi^0).
\]
Here the incoming potential occurs because the outgoing tests with poles in $A$ are adjointed. The source is even in the second transverse coordinate $x_2$, as is $\psi$. In an oriented orthonormal frame with third axis $\beta/k$ and second axis $e_y$, the two spinor rows say $D_{\beta/k}\psi=-k\psi$ and $(D_{e'_x}+iD_y)\psi=0$. These equations follow directly by taking positive and negative eigenvectors for $\sigma\cdot\beta$. Reflection $x_2\mapsto-x_2$ preserves $A$ and changes the sign of only the second derivative in the latter equation. Consequently both transverse derivatives vanish and connectedness gives
\[
                        \psi=C e^{-i\beta\cdot x}\quad\text{in }A.       \tag{7}
\]
No conclusion is made about the potential outside $B$.

### A high-order bound with the radial weight retained

Use $s=\rho^2/2$ and choose a rectangle $\{s\text{ near }s_0,\ z\in J\}$ with closure inside the open positive meridian of $A$, with $s_0>0$. Regard the axial $\phi^0$ as a function of $s,z$. Put $f(s,z)=e^{-2iaz}\phi^0(s,z)$, $\mathcal Z=\partial_z^2+k^2$, and let $\psi_m$ be the coefficient of $e^{im\varphi}$ in $\psi$. For positive integers $m$ define
\[
 u_m(s,z)=m!(-ib\rho)^{-m}\psi_m(\rho,z),\qquad
 F_m(s)=\sum_{\ell\ge0}
     \frac{(-2b^2s)^\ell}{\ell!(m+1)(m+2)\cdots(m+\ell)} .
\]
Empty products are one. The Fourier coefficient of $e^{-2ib\rho\cos\varphi}$ is $(-i)^m J_m(2b\rho)$, by expanding the two exponentials in $e^{\pm i\varphi}$. Applying the full cylindrical Laplacian of order $m$ gives the exact distributional equation
\[
       -2s \partial_s^2 u_m-2(m+1)\partial_s u_m-\mathcal Z u_m
                           = F_m(s) f(s,z).                             \tag{8}
\]
On the inner rectangle $u_m$ and each fixed number of derivatives are $O(2^{-m})$ by (7) and the same series with $b$ halved. Fix $R$ in the $s$ variable strictly larger than the maximum $s$ of the entire closed body $B$.

On $s_0\le s\le R$, $z$ in compact subintervals of $J$, $u_m$ is uniformly bounded. Near $R$ it and its first $s$ derivative are exponentially small. Here are details of the uniform estimate; the normalization by $\rho^{-m}$ makes an ordinary unweighted bound insufficient. Write $\rho'$ for the radius of a source point. The angular kernel used in the convolution is a constant times
\[
 \frac{e^{-ik\sqrt{Q(\theta)}}}{\sqrt{Q(\theta)}},\qquad
 Q(\theta)=\rho^2+\rho'^2+(z-z')^2-2\rho\rho'\cos\theta .
\]
For $z'\ne z$, $\rho'>0$, move the angular integral for its $m$th Fourier coefficient to $\theta-i\eta$ where $\eta=|\log(\rho'/\rho)|$. The whole strip swept out has
\[
    \operatorname{Re} Q \ \ge\ (z-z')^2+
            (\rho^2+\rho'^2)(1-\cos\theta)\quad\text{if }\cos\theta\ge0.
\]
For negative cosine it is at least $(z-z')^2+\rho^2+\rho'^2$. The complex modulus of $Q$ stays bounded on the fixed integration ranges. The square root thus continues from the positive one, with no loss from the exponential. Since $\rho$ is bounded below, the resulting integral is bounded by
\[
 C e^{-m\eta}\bigl(1+|\log|z-z'||\bigr)
\]
by integrating the inverse square root near $0$. The omitted equal-height slice and the source axis are null sets. The normalized source coefficient contributes the factor $(\rho'/\rho)^m F_m(\rho'^2/2)$ with $F_m$ uniformly bounded. The combined geometric factor is at most one, and in a neighborhood of $R$ at most $\tau^m$ for a fixed $\tau<1$. Integration of the logarithmic bound against the compact bounded source proves the assertion for values. Near $R$ one can shift by $\eta/2$ instead; the radial gap supplies a uniform positive lower bound for $\operatorname{Re} Q$, also in a small neighborhood for the physical radial derivative with this contour fixed. Differentiation brings at most the additional factor $O(1+m)$ from normalization. This proves the asserted derivative estimate.

### The height moments forced by one bank

Let $I_j(z)=\int_{s_0}^R s^j\phi^0(s,z)\,ds$ as distributions in $J$. We claim, for $n\ge0$, that if $I_0,\ldots,I_{n-1}$ vanish, then
\[
             (\partial_z^2-4ia\partial_z-3k^2)^n I_n=0.                 \tag{9}
\]
For $n=0$ this is $I_0=0$ without any previous assumption. Use
\[
 B_j=\int_{s_0}^R s^j u_m\,ds,\qquad A_j=\int_{s_0}^R s^j F_m(s) f\,ds.
\]
Twice integrating (8) by parts in $s$ yields
\[
  2j(m-j)B_{j-1}-\mathcal Z B_j=A_j+O(e^{-\epsilon m})
\]
for fixed $j$, with the first term absent at $j=0$. All estimates hereafter are on distributions tested in a compact subinterval of $J$; boundary estimates follow from the two preceding paragraphs. Recursive substitution up to $j=n+1$ and boundedness of $B_{n+1}$ give
\[
  \sum_{j=0}^n
 \frac{\mathcal Z^j A_j}{2^j j! (m-1)(m-2)\cdots(m-j)}
               = O(m^{-n-1}).
\]
Indeed the omitted term involving $A_{n+1}$ and the remainder involving $B_{n+1}$ each have the denominator of order $m^{n+1}$. When all earlier $I_j$ vanish, the defining series yields for $j\le n$
\[
 A_j= \frac{(-2b^2)^{n-j}}{(n-j)!m^{n-j}}\, e^{-2iaz} I_n
                           +O(m^{-(n-j+1)}).
\]
This estimate and its differentiated distributional versions follow by uniform boundedness of $s$ and the exponential series. Multiply the previous sum by $m^n$ and pass to the limit. The binomial theorem gives $(\mathcal Z-4b^2)^n(e^{-2iaz}I_n)=0$ after multiplication by $2^n n!$. This is (9) since $a^2+b^2=k^2$.

If two different nonaxial values $a,a'$ were possible, the two characteristic polynomials in (9) would have no common complex root: subtraction would force that root to be zero, contrary to the constant term $-3k^2$. Their powers are coprime as well. Applying a polynomial Bézout identity to the distributional equations proves by induction that every $I_n$ is zero. Continuity of the zero extension and polynomial density on the fixed radial interval now imply $\phi^0=0$ on $[s_0,R]\times J$. This region contains an open piece of the shell, since the starting rectangle is strictly in $A$, $A$ is compactly contained in $B$, and $R$ lies past $B$. The shell is connected: each component has to reach the connected outer collar, since paths to infinity in the connected exterior of $A$ can be stopped at their first exit from $B$. Unique continuation gives $\phi=0$. This also explains the real-field claim, since for a real $\phi$ conjugation of (9) supplies the equation with $-a$.

These statements do not force the failure of the one-bank condition at the prescribed pole. At $\beta=kd$ the coefficient $c$ vanishes in (4) and the normalization in (8) is unavailable. The physical input is fixed, and no additional direction is supplied by the problem.

## 5. An additional tilted one-bank zero forces algebraic radial branches and forbids an outer torus at a match

Here assume a genuine prescribed match and take $\phi=U|_\Omega$. The following statements concern a hypothetical additional one-bank zero on the sphere of Section 4, with $a\in(-k,k)$. The prescribed pole itself is not an additional zero.

Use the same $s_0,J$ and fix this single $a$. Define $\lambda_1,\lambda_2$ to be the roots of $\lambda^2-4ia\lambda-3k^2=0$. Every moment $I_n$ in Section 4 then belongs on $J$ to
\[
       \mathcal V=e^{\lambda_1 z}\mathbb C[z]+e^{\lambda_2 z}\mathbb C[z] .          \tag{10}
\]
The two roots may coincide. Indeed the expansion preceding (9) can be taken through order $m^{-n}$ without setting the lower moments to zero. All factors involving $m$ apart from the convergent series for $F_m$ are rational, and the series can be truncated after $\ell=n$ with distributional error $O(m^{-n-1})$. In the coefficient of $m^{-n}$, $e^{-2iaz}I_n$ enters only through $j+\ell=n$, exactly as in (9). Every other term is a constant-coefficient derivative combination of $e^{-2iaz}I_j$ for $j<n$. The coefficients vanish successively by multiplying by powers of $m$ and passing to the limit. Thus for $n\ge1$ the left side of (9) is a constant-coefficient derivative combination of the lower $I_j$. Starting with $I_0=0$ proves (10) by induction, since solving any power of the indicated second-order equation with right side in $\mathcal V$ preserves that space. The latter assertion follows by factoring into first-order operators; the resonant factor integrates a polynomial and the nonresonant factor is invertible on polynomials of bounded degree. Distributional homogeneous solutions of the first-order factors are constant after exponential conjugation.

Now restrict $J$ to a smaller open interval of regular heights of both banks, avoiding polar points. Such intervals exist by the smooth one-dimensional height maps, compactness and Sard's theorem. The intersections are finitely many graphs on a sufficiently small interval. Keep only intersections with $s>s_0$. There is at least one from each bank. No wall pressure vanishes identically on a subarc, by the actual zero trace and boundary Cauchy uniqueness. Thus shrink once more so that every retained pressure is nonzero. Denote their distinct positions and weights by
\[
       s_\nu(z)=\rho_\nu(z)^2/2,\qquad
       c_\nu(z)=\epsilon_\nu\frac{\rho_\nu(z)q_\nu(z)}
                           {|(\nu_{\rm mat})_\rho(z)|},
       \quad \epsilon_\nu=1\text{ on }A,\quad -1\text{ on }B.
\]
As in Section 4 all $I_j$ use the same lower endpoint $s_0$ in the material of $A$. Differentiating the zero extension distributionally gives
\[
       M_j=(\partial_z^2+k^2)I_j+2j^2 I_{j-1}
             =\sum_\nu c_\nu s_\nu^j\ \in\mathcal V,                    \tag{11}
\]
where the second term is absent for $j=0$. In fact $\Delta_{\rm ax}=\partial_z^2+2\partial_s s\partial_s$ and the zero extension has source $q_A dS_A-q_B dS_B$ for $\Delta+k^2$. The coarea factor on each graph is precisely as displayed. There are no endpoint terms at $s_0,R$.

If there are $N$ retained points, the Hankel matrix $(M_{i+j})_{i,j\ge0}$ has rank exactly $N$ pointwise on the interval by the Vandermonde determinant. Write $M_j=e^{\lambda_1 z}P_j+e^{\lambda_2 z}Q_j$ with polynomials, combining into a single polynomial sequence if the roots coincide. For distinct roots every $(N+1)$-minor is identically zero. Dividing by the common exponential gives a polynomial in $e^{(\lambda_2-\lambda_1)z}$ with polynomial coefficients. Each coefficient is zero by independence of exponentials of distinct linear exponents over the polynomials, proved for instance by applying powers of constant-coefficient first-order annihilators of all but one summand. Its constant and leading coefficient show that the two polynomial Hankel matrices separately have rank at most $N$ over $\mathbb C(z)$. Each sequence then has a nonzero linear recurrence over that field: its first $N+1$ columns are dependent as sequences, since otherwise a finite set of rows would detect independence. Multiplying the two recurrence polynomials in the shift and clearing denominators yields a nonzero polynomial $P(s,z)$ annihilating the combined sequence. By (11) and the Vandermonde determinant,
\[
                      P(s_\nu(z),z)=0
\]
for every retained branch. This conclusion applies without analyticity of the inner wall.

For the topological consequence one must avoid extraneous roots of this polynomial. Use the *minimal pointwise* monic recurrence
\[
        T(s,z)=s^N+\sum_{j=0}^{N-1} T_j(z)s^j .
\]
Solve it from the leading $N$ rows of (11). Its determinant never vanishes on the chosen interval. The coefficients are quotients of entire functions by (10), and after multiplication by that determinant one obtains a polynomial in $s$ with entire coefficients in $z$. For each height on the interval its roots are **exactly** the $N$ retained positions, since the weights are nonzero and the positions distinct.

In a physical match the outer wall is an interior zero of the actual inner exterior field. Its meridian is analytic at positive radius. For detail, at a zero take a nontrivial real component of this analytic solution. Its first nonzero term is a homogeneous harmonic polynomial in two variables by the positive-radius equation, with simple angular zero rays. Dividing out the radial order in polar blow-up and applying the analytic implicit function theorem at the tangent gives the unique analytic arc through this tangent, using signed radius across the point. This arc contains the smooth wall germ. The same argument covers pressure zeros.

The determinant-cleared $T$ therefore vanishes identically on the connected positive-radius outer meridian by continuation from any retained outer arc. If $B$ misses the axis then, at every chosen height, the material interval of $B$ containing $s_0$ has a lower endpoint $0<s<s_0$. This additional outer intersection cannot be a root of $T$ on that interval. This contradiction excludes the extra nonaxial one-bank zero for a genuine matched pair with $B$ toroidal. More generally it excludes any configuration with an omitted positive-radius outer intersection below a chosen interior point of $A$ on a regular slice. It does not exclude a match with only the prescribed axial test, even for a torus.

There is a further orientation restriction. Write the rational function $\sum_\nu c_\nu/(s-s_\nu)=V(s,z)/T(s,z)$. The numerator is the polynomial part at $s=\infty$ of $T(s,z)\sum_{j=0}^{N-1}M_j(z)s^{-j-1}$, so its coefficients too are meromorphic on the full complex height plane, with the same denominator available. At the outermost retained point $\nu_\rho>0$, so
\[
                \nu_\rho V(s,z)=-\rho q_B\,\partial_s T(s,z).
\]
After clearing denominators this identity extends along the connected positive meridian of $B$ because both its normal and actual pressure are analytic there. It contradicts (11) on a retained outer arc with $\nu_\rho<0$. Combining this with the omitted-point obstruction, every regular slice through $A$ must intersect $B$ in a single radial interval from the axis, if such an extra tilt exists. Indeed an additional interval gives a second left endpoint at positive radius either below $s_0$ or above it. The preceding choice of the open interval avoiding pressure zeros can be carried out around neighboring regular slices, since regular crossings persist.

## 6. Where the argument stops

In N104 the full local twist test at $kd$ is automatic for every axial shell mode. Statement (1) does not change this: in (4) the coefficient of the newly separated component is exactly zero there. An actual match selects an outgoing $g_\phi$ at that one pole. It does not assert even a first-order persistence under moving the test direction on a fixed shell. Rotating the entire physical configuration moves the walls and both the solution and the tests. Ignoring those derivatives would invalidate (5) as a claim about an additional zero.

Likewise the high-order one-bank calculation does not supply a tilted zero from an axial one. The nonzero tilt creates the Fourier factor $(-ib\rho)^m/m!$ in (8), which is identically absent at $b=0$. The full local results hold also for the genuine mixed double walls of R998 because they use only the Dirichlet shell condition. Their descendant fails outgoingness by the incoming angular symbol in N104. In particular the new local separation and angular isolation do not prove that the prescribed outgoing intersection is empty. This remains the first missing physical implication.

## 7. Some finite longitudinal moment is also detected by one bank

For the frozen shell and the same direction $d$, the derivative order of the one-bank functional $a\mapsto\mathcal F_{ad}(\phi)$ at $a=k$ is bounded above uniformly over fixed nonzero $\phi\in E^{\rm ax}$. The mode here is held fixed while differentiating. This does not furnish an order-one bound for this smaller test space.

Indeed if all derivatives vanished against every outgoing test, analytic continuation of the compactly supported integral in $a$ and (4), whose coefficient is $(k-a)e_2$, would give
\[
          \int_{x_z=z}\phi^0(x)\overline{h_2(x)}\,dx_\perp=0
\]
for each height by ordinary Fourier uniqueness. The integrand is extended by zero through $A$ and beyond $B$; continuity and bounded support give a continuous slice integral. Fix that height and let $\psi_z$ be the incoming potential of the planar density $\phi^0(x_\perp,z)$ on that plane. By the outgoing test kernels with poles in $A$, $(L+k)(\psi_z e_2)=0$ in $A$. The complement of the compact support on the plane is connected, since one can pass from one half-space to the other outside a large disk. Continuation gives this equation in that whole complement. The longitudinal row forces a constant modulus on vertical rays above the plane and decay gives zero. Thus the locally integrable potential vanishes almost everywhere and its distributional source is zero. This applies to every height, proving $\phi=0$.

On the finite-dimensional axial eigenspace, the descending chain of common kernels of the derivative tests through successive orders must therefore reach zero at a finite order. A finite number of individual tests suffices there as well. No persistence is supplied by the actual equality, which is only at the prescribed pole.
