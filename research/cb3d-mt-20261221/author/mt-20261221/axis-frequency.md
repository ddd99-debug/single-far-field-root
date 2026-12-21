# From the static Kelvin calculation to a true positive frequency

This section provides the finite-dimensional part of the crossed-axis argument. All auxiliary fields and arbitrary data in it are **tests of a linear range**. Only real shape changes and the original fixed plane will be used for the actual nonlinear solution.

## 1. A range independent of the fine arms

Use the symmetric position of the unit sphere $S$ about $O=(0,h,0)$ in the orthonormal coordinates $(x,y,t)$ of the line $L$. Write $\rho^2=x^2+y^2$, $x=\rho\cos\phi$, $\delta=1-h^2>0$, $U=\delta+\rho^2+t^2$, $\tau=t/U$, with projected disk $D$ in $(U,\tau)$ and open solid torus $T$ as in the geometry construction. Use the *long* disk when the physical apparatus is present. Here $U$ denotes a coordinate. Write $P_\pm=(0,0,\pm\sqrt\delta)$, and denote spherical inversion by $X\mapsto X'$. A source position $Y$ lies in $\Omega$ if it is strictly outside the closed core ball, $Y\in T$ and the entire closed segment from $O$ to $Y'$ is in $T$. This open set contains the added material outside the core in its interior, and its closure contains the attached boundary there. We use that it has a nonempty open part where $x\ne0$.

For real $K\ge0$ let $G^S_K(X,Y)$ be the outgoing exterior Dirichlet Green function of the ball for $\Delta+K^2$, with negative unit point source, and decaying normalization at zero. At $Y\in\Omega$ continue in $X$ through $S$ by (R6)–(R8). Define $b_K(Y)$ to be the first cosine trace of this continuation on $\partial T$,
$$
           b_K(Y)(s)=\int_0^{2\pi} \cos\phi\,
                       \widetilde G^S_K(X(s,\phi),Y)\,d\phi ,
$$
where $s$ is arclength on the meridian in the ordinary $(\rho,t)$ coordinates. It is a smooth element of $\mathcal Y=h^{m+\alpha+3/2}(\partial D;\mathbb C)$, $m\ge6$ integral, $0<\alpha<1/2$. It depends real analytically on $K$, as justified below. The sources in the continuation are strictly inside $T$ by definition of $\Omega$. On a neighborhood of the observation surface the field solves the ordinary homogeneous equation even through the sphere.

For $f\in\mathcal Y$ take the outgoing solution outside $\bar T$ with boundary value $\cos\phi\, f(s)/\pi$, using decay at $K=0$. Let $\mathcal L_K f$ be the pair of $x$ derivatives of this solution at $P_+,P_-$. The linear map is bounded, onto $\mathbb C^2$. To see independence, test on first cosine traces of the outgoing **free** kernel with pole in $T$. The projected solution has at axis points the same $x$ derivative as the unprojected solution, by the Taylor formula for the first mode. A relation would give a linear combination of two distinct dipole kernels vanishing on an open set of pole positions. Continuation off the two poles and the nonzero leading singularity at each pole force zero coefficients. For all $Y\in\Omega$,
$$
                     \mathcal L_K b_K(Y)=0.                     \tag{A1}
$$
Indeed the projected continuation is the indicated exterior solution and the two $x$ directions are tangent to the sphere. Exactly the same constraint holds for a continued physical first cosine trace in the symmetric **sphere position**, whether or not the apparatus is symmetric, provided the sources are confined to $\bar T$ after continuation and the two sphere tips are kept. For the total field the incident wave has zero first cosine projection.

We prove, for all $K$ near one outside a discrete exceptional set, that every *smooth density* $g(s)$ such that
$$
               \langle g,b_K(Y)\rangle=0\quad(Y\in\Omega)        \tag{A2}
$$
annihilates **precisely as a consequence of (A1)**, namely it belongs to the span of the two continuous rows of $\mathcal L_K$. Pairings in this section are complex bilinear. A smooth density suffices by the linear regularity result on the true physical shape derivative. The assertion is uniform over all symmetric receivers with these fixed $S,D$, even if the fine geometry is adjusted when $K$ changes.

## 2. The zero-frequency calculation, including arbitrary distributions

At $K=0$ let $\Psi$ be the free Newtonian potential of the surface distribution
$$
   v\longmapsto \left\langle g,\int\cos\phi\,v(X(s,\phi))\,d\phi\right\rangle .
$$
We allow any $g$ in the complex dual of $\mathcal Y$, hence a distribution of finite order by restriction to smooth functions. Since $T$ is connected, off the axis, and by rotational projection, in $T$ we have $\Psi(X)=x\,H(U,\tau)$ with analytic $H$ on $D$. At zero frequency the continued sphere Green function is exactly
$$
              \Phi_0(X-Y)-\sqrt q\,\Phi_0(X-Y'),\qquad
          q=|Y-O|^{-2},\quad \Phi_0(Z)=(4\pi|Z|)^{-1}.
$$
It vanishes on the sphere by the distance formula there, has the prescribed exterior pole and decay, and is the continuation by ordinary harmonic uniqueness across the sphere or (R6). Thus (A2) on an open chart with $x\ne0$ means
$$
                  H(U,\tau)=q^{3/2} H(qU,\tau).                 \tag{A3}
$$
Here $x'=qx$ and $(U,\tau,q)$ are independent local coordinates: $t=\tau U$, $y=(U+2h^2-1-1/q)/(2h)$ and nonzero $x$ is recovered with a fixed sign. Differentiating in $q$ and continuing analytically in $D$ gives
$(U\partial_U+3/2)H=0$. Locally $H=U^{-3/2}c(\tau)$. Since $\Psi$ is harmonic,
$$
         (\partial_{\rho\rho}+3\rho^{-1}\partial_\rho+
                                      \partial_{tt})H=0
$$
in ordinary variables. On any small slice of constant $U$ this gives a linear second-order ODE for $c$, with highest coefficient $U^{-3/2}|\nabla_{(\rho,t)}\tau|^2>0$ because $(\rho,t)\mapsto(U,\tau)$ is nonsingular there. Values of $c,c'$ at one point determine $H$ on a rectangle, hence everywhere in $D$. This bounds the dimension by two provided the map $g\mapsto H$ is injective.

If $\Psi=0$ in $T$, take any smooth trace on $\partial T$ and its decaying harmonic exterior extension, extended smoothly into $T$ with all boundary jets matching. The extension exists by ordinary smooth extension in a normal collar. Its Laplacian is supported in $\bar T$ and flat at the boundary. Pairing with $\Psi$ gives zero by cutting that Laplacian off from the boundary and passing to the limit in smooth test norms. By the distributional equation this pairing also equals minus the surface source on the given trace, since the commutator with a cutoff at infinity tends to zero (both potentials are $O(r^{-1})$ with gradient $O(r^{-2})$). Traces $\cos\phi\,f(s)/\pi$ give arbitrary smooth $f$. This proves injectivity even for distributions. Smooth functions are dense in the little space. Thus (A1) gives the entire annihilator at $K=0$.

## 3. A fixed analytic family paying the high modes

Choose **one fixed** smooth legal comparison apparatus $A^*$ with the same sphere, long torus, and full finite contact cover. One may take the symmetric base built at frequency one. No change with $K$ is made to this apparatus. We do not impose its physical pressures when defining the following linear tests.

For each designated collar use the **complex** Dirichlet data
$$
             z_0^2\gamma(s)\chi(z_0)
                            (e^{-z_0^4D_s^2}a)(s)
$$
on the actual wall, where $z_0$ is the angular increment of that collar, and prescribe zero elsewhere. Solve the outgoing problem of $A^*$ with these data and no incident field. Continue past the sphere and take the projected trace. These operations are linear. For smooth controls this means continuing the exterior field wherever the observation evaluates it, using (R6)–(R8). One can smoothly extend into the added material before continuing. To verify this prescription, extend only away from the sphere for the nonzero data, which have a fixed positive distance from it. For the zero-trace parts of the solution one can simply use the $H^1$ extension by zero. Thus this produces a field $\widehat V\in H^1_{\rm loc}$ in the exterior of the sphere, with zero trace on the whole sphere, equal to the chosen field outside $A^*$. The first projection on $\partial T$ is independent of the extension: a direct or endpoint evaluation and every intermediate radial evaluation are outside the added open material. An interior intersection on such a segment would put the observed point of $\partial T$ strictly in $T$ by the segment condition. At a boundary contact the common trace is used. For any zero-extension choice above the same holds by continuity, with no jump of values. Formula (R7) is valid distributionally off the center, or one may first work locally off all the possible sources. The sources of the extension and all their spherical images and segments are contained after projection in the closed torus. This proves homogeneous propagation in the complementary open set, including the axis. In particular these projected traces obey (A1), since the original field vanishes on the two exposed sphere patches.

Use the linear expansion and estimates of the contact chapters, with complex amplitude one in place of the velocity-to-data coefficient. The principal row $Q(s)$ is independent of $K$ and nowhere zero. Indeed on at least one active chart the integral in (C3) is positive, the corresponding cosine and the direct or reflected multiplier are nonzero, and we have prescribed the unit amplitude instead of the pressure. The equations are complex linear at this step. Use the smooth fixed column $B=Q^*/|Q|^2$ and the fixed order $3/2$ multiplier of the inverse chapter to give controls $a=B\Lambda^{3/2}f$. Denote the resulting observation by $T_K f$. We have on $\mathcal Y$
$$
                         T_K=I+C_K                         \tag{A4}
$$
with $C_K$ compact. This follows from (S6), the extra order in the Volterra term, and the smooth crossed contributions. Initially the formula holds for smooth $f$, then by bounded extension. In particular the two rows (A1) hold for its full image. We use $T_K$ solely for a Fredholm argument. It has no meaning as a real nonlinear wall control.

Here are analytic dependence details, including at the zero endpoint.

* Truncate at a sphere of radius $R_b$ containing all sets under consideration and use the exact exterior map as in lines-base §3. On degree $l$ its eigenvalue at frequency $K$ is
$$
    d_l(K)=\frac{-(l+1)+i z+z\,P_l'(z)/P_l(z)}{R_b},
                 \qquad z=K R_b,
$$
where $P_l(0)=1$ and $h_l^{(1)}(z)$ is a nonzero constant times $e^{iz}z^{-l-1}P_l(z)$. To check the required uniform analyticity, the outgoing radial recurrence gives
$$
       P_l(z)=\sum_{j=0}^l \frac{(-iz)^j}{j!}
                        \prod_{\nu=0}^{j-1}\frac{2(l-\nu)}{2l-\nu}.
$$
This formula also follows by substitution in the radial equation and equating polynomial coefficients. Each product is at most one and tends to one at fixed $j$, so $P_l\to e^{-iz}$ uniformly with derivatives on compact sets. The finitely many low-degree polynomials are nonzero on the real nonnegative segment by the Wronskian and normalization. Thus a common complex neighborhood of $0\le K\le 2$ has no zeros, and the boundary multipliers divided by $1+l$ are uniformly bounded and holomorphic on smaller neighborhoods. Cauchy estimates give holomorphy in the trace operator norm.
* For any of the fixed exterior problems the truncated form is invertible there after shrinking the neighborhood. On the real segment use the spherical estimate of lines-base §3 with $z=K R_b$, and shift by a large positive mass to obtain coercivity, then compactness, outgoing uniqueness and the Fredholm alternative. At $K=0$ the decaying problem has the same assertion directly from the strictly negative eigenvalues of the exterior map and the Dirichlet energy. Inversion persists analytically by the Neumann series. With smooth boundary data, lift them in a fixed collar and use local regularity up to the wall. This gives locally bounded norms at every fixed order for smooth fixed data. Holomorphy follows first weakly in the energy space, and then in any fixed lower smooth norm by the Cauchy integral formula and these bounds (or local estimates on difference quotients). For an isolated pole subtract the free fundamental solution and treat its smooth boundary data. The radial kernel of (R6) is holomorphic by its locally normally converging series, with the same property for any fixed spatial derivatives on the one-sided triangle by its integral recurrence. This proves the assertions for $b_K(Y)$, also across the sphere by interior estimates in source-free neighborhoods.
* The bounds for (A4) are locally uniform in this complex neighborhood. In the high-frequency spatial construction the leading equation (S4) is unchanged, the recursion is polynomial in the lower-order Helmholtz coefficient, and the residual is estimated using precisely the fixed bounded inverse just proved. The Volterra and cross estimates use the same compact spatial patches and the locally uniform bounds of the kernel. The multiplier bounds therefore hold locally uniformly for (A4). On trigonometric polynomials the output depends holomorphically on $K$ by the preceding smooth-data argument. Density and uniform boundedness give strong holomorphy on the little space. Cauchy estimates on the smaller neighborhood, uniform over the unit ball of inputs, then give holomorphy in operator norm. One can take a connected neighborhood of the real segment throughout.

## 4. The finite augmentation and transfer

At $K=0$, $T_0$ has index zero. Let its nullity be $d_0$; its cokernel has the same dimension. Since both independent rows $\mathcal L_0$ vanish on its image, $d_0\ge2$. The entire family of columns $b_0(Y)$ spans the rest of $\ker\mathcal L_0$ modulo $\operatorname{im}T_0$. Otherwise a functional by finite-dimensional separation on that quotient, composed with projection, violates §2. Choose $d_0-2$ such columns at **fixed** source points and two further smooth columns $w_1,w_2$ completing the quotient. Together they form $V_0$. Choose $d_0$ smooth testing rows $J$ separating $\ker T_0$ (Fourier coordinates suffice). Let $V_K$ use the same points for $b_K$ and the same last two smooth columns. Then
$$
          \mathcal A_K(f,c)=(T_K f+V_K c,\ J f)
       \quad\text{on}\quad\mathcal Y\times\mathbb C^{d_0}
$$
is an analytic identity plus compact family, invertible at zero by the quotient and the kernel tests. It is therefore invertible on the real segment except at isolated points. To recall the short proof, near any parameter choose a fixed finite-rank approximation of the compact part there to within $1/3$ in norm by bounded finite Fourier summation, possible by compactness and strong convergence on the little space. Absorb the analytic small remainder into an invertible factor. The remaining invertibility condition is the nonvanishing of an ordinary analytic determinant on a fixed finite-dimensional space, by the identity for $I+AB$ and $I+BA$. It is either identically zero locally or its zeros are isolated. Overlapping disks from zero rule out the former case by analytic continuation. In particular there are admissible $K$ in every open interval about one.

At such a $K$, any $g$ satisfying (A2) and annihilating $T_K$ lies in a subspace of dimension at most two by the invertibility of $\mathcal A_K$. This subspace is exactly the span of the two independent rows (A1). We verify the only extra assertion required, that a **smooth** $g$ satisfying (A2) always annihilates $T_K$.

Denote by $\mu_g$ the exterior-of-sphere functional pairing $g$ with the continued projection. It is continuous on local $H^1$ of functions zero on $S$ on a sufficiently large fixed compact collar, with a bound by the $H^1$ norm on that bounded region. Indeed the direct and reflected endpoint terms are traces on smooth surface portions with bounded weights. The intermediate terms are integrals of such traces under smooth uniform radial diffeomorphisms. In detail, for $X$ inside the sphere on the observation torus, parameterize the radial integration by $\lambda=\sigma-s_{\log}$, $\sigma=\log(1/|X-O|)$. The evaluated point is $O+e^{-\lambda}(X'-O)$ with $0\le\lambda\le\sigma$. At fixed $\lambda$ the map is a uniform smooth diffeomorphism on this compact target away from the inversion center. The moving restriction only cuts down a surface integral with bounded weights. Use the zero extension across $S$ to apply the trace bound. All weights and the maximum $\sigma$ are bounded for this fixed torus.

Let $Z$ be the zero-Dirichlet outgoing solution in the sphere exterior with this dual source, with sign chosen so that $Z(Y)=\langle g,b_K(Y)\rangle$ in $\Omega$. This follows by the bilinear Green identity, using the negative point-source convention with $(\Delta+K^2)Z=-\mu_g$. The trace bound and the truncated inverse give local $H^1$. The functional vanishes on tests supported in $\Omega$ by the segment definition. The Green identity at interior points can equally be obtained by testing with smooth approximations to a point and using separated supports. Hence $Z=0$ on $\Omega$ by (A2).

For a smooth $f$ use the comparison solution and its extension $\widehat V$ in §3. With $a_K$ the complex **bilinear** truncated form (conjugations dropped from the test, $K^2$ for the mass coefficient), $\mu_g(\widehat V)=a_K(Z,\widehat V)=a_K(\widehat V,Z)$. Symmetry follows by the outgoing exterior Green identity or real spherical harmonics. In the added material strictly outside the sphere, $Z$ is zero, and its restriction to $G_{A^*}$ has zero trace on the full wall. Indeed the added open part lies in $\Omega$; trace agreement holds on the smooth added faces, and the original sphere has zero trace. Thus the last form is the exterior form for the comparison solution against a zero-wall test, and is zero. This argument does not require the data of the comparison solution to vanish at the *other* wall points. By density $g$ annihilates $T_K$. This proves the claimed transfer.

The frequency choice only avoids a discrete set for this linear proof on the one fixed geometry. It makes **no nonresonance assumption on the given physical problem**. In the construction one picks such a model $K$ inside the pressure calibration interval, then rescales the entire finished configuration.
