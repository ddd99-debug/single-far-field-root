# A physical obstruction for the complete critical tail

The argument uses the local transfer in **../mt-spectrum-20261221/sp7-exact-sharp.md**, §§2–5. It treats the actual infinite sequence of derivatives of a single analytic input, including omission of arbitrary finite initial degrees. The application is to (R22)–(R24) of **../mt-20261221/sharp-close.md** and (H20)–(H23) of **sharp-high.md**. No preassigned exterior nonzero reading is used.

## 1. Geometry, functional and theorem

Let $X=(a,u,s)$, $M(a,u,s)=(u,a,s)$, $R_u(a,u,s)=(a,-u,s)$, and define
$$
 \Omega=a\partial_u-u\partial_a,\qquad
 D_m=\Omega\prod_{j=1}^{m-1}(\Omega^2+j^2),\qquad
 p_m(q)=\prod_{j=0}^{m-1}(q+j^2),\qquad m\ge1 .
$$
Thus $\Omega D_m=p_m(\Omega^2)$. The wave number is $\kappa>0$. Assume $E$ is a real Helmholtz solution analytic near the origin. For $A>0,\ e>0$ put
$$
          \mathcal T_{A,e}=\{(a,u,s):a>A,\ |u|,|s|<e\}.
$$
For the following first version assume

* $E$ is analytic throughout $B_b(0)$ with $b>r>0$.
* The germ of $E$ extends as a real Helmholtz solution along the whole positive $a$-axis to infinity, with consistent germs including a half-tube $\mathcal T_{A,e}$ and an exterior of a ball. There, for fixed $c\ne0$ complex and a real unit direction $d$ with $d_a d_u\ne0$,
$$
                E(X)=\Re\{c\,e^{i\kappa d\cdot X}\}+Q(X).          \tag{L1}
$$
Every fixed Cartesian derivative of $Q$ is $O(|X|^{-1})$ at infinity, locally uniformly in directions near $e_a$. This includes real parts of outgoing fields and real cosine potentials of finite signed sources in a compact ball. A fixed nonzero complex scale in the incident coefficient here accommodates the change of units and the phase translation to $P$.

Let $\xi\in\mathcal A=\{\xi_a<0,\ R=|\xi|\ge1\}$, $\gamma>0$, $\lambda\le1$, and
$$
 dM_\lambda(\xi)=\mathbf 1_{\mathcal A}
       \exp\!\left[-2\gamma R^2/\log^\lambda(e+R)\right]d\xi .
$$
Use finite real sums $P=\sum_{n>N}P_n$ of homogeneous harmonic polynomials of the indicated degrees, antisymmetric under $M$, with no transverse azimuthal modes $|j|<m$. Here $N$ is **any** fixed finite nonnegative integer. For the exact $S_n$ of (U1) of **sp7-exact-sharp.md** put
$$
 \mathcal L_E(P)=-\sum_{n>N}\frac{r^n P_n(\partial)E(0)}{(2n-1)!!},
 \qquad
 \mathcal H P(\xi)=\sum_{n>N}P_n(\xi) S_n(\kappa r/R).                \tag{L2}
$$

**Theorem.** Suppose the analytic germ on the transversal plane has the form
$$
          f(a,s):=E(0,a,s)=\sum_{\ell=0}^q a^\ell b_\ell(s)        \tag{L3}
$$
for some finite $q$, with real analytic coefficient germs $b_\ell$. Then there is no constant $C<\infty$ such that
$$
           |\mathcal L_E(P)|\le C\|\mathcal H P\|_{L^2(dM_\lambda)}   \tag{L4}
$$
on these tests. This also excludes a continuous representative for any smaller test norm, in particular after the angular projection and the further weights of **sharp-high.md** with $m=3$.

More generally, for an arbitrary analytic $f$, define a differential operator on the two real coordinates by
$$
              \Lambda=-a^2(\partial_a^2+\partial_s^2+\kappa^2)
                              -a\partial_a .
$$
If (L4) holds, the germ $p_m(\Lambda)f$ must continue real analytically along the positive $a$-axis to a half-tube on that plane, with
$$
 \begin{split}
  a^{-2m}[p_m(\Lambda)f](a,s)
     &=(-\kappa^2 d_u^2)^m
                \Re\{c\, e^{i\kappa(d_a a+d_s s)}\}+O(a^{-1})
                        \qquad (a\longrightarrow+\infty).          \tag{L5}
 \end{split}
$$
The estimate holds uniformly for $s$ in smaller fixed intervals there, also after any fixed number of $s$ derivatives. This is an incident-wave condition on the analytic trace, independent of the representative norm. It concerns a particular differential expression and does not assert global continuation of $f$ itself. We give a second version that needs no full analytic ball of radius $>r$.

## 2. The critical transfer and the omitted degrees

Assume (L4). Real Hilbert space representation on the closure of the range gives $\nu=h\,dM_\lambda$ with $h\in L^2(dM_\lambda)$ and $\mathcal L_E(P)=\int \mathcal H P\,d\nu$. Put $\mu=(\nu-M_\#\nu)/2$ and
$$
 V(X)=\int\frac{r\cos(\kappa|X-Y|)}{R|X-Y|}\,d\mu(\xi),\qquad
                          Y=r\xi/R^2 .
$$
Then $\int \exp(c_1 R^2/\log(e+R))\,d|\mu|<\infty$ for some $c_1>0$ by Cauchy–Schwarz. The sources are in $\{|Y|\le r\}$ outside the open wedge $a>0,\ u>0$. There is no boundary condition imposed on $V$ at a physical wall. It is analytic in the wedge and outside the closed source ball. Let $E^-=(E-E\circ M)/2$. For every homogeneous harmonic $P_n$ with the stated azimuthal gap, without requiring antisymmetry, (U6) of **sp7-exact-sharp.md** after scaling by $r$ gives
$$
    P_n(\partial)V(0)=(2n-1)!!\,r^{-n}\int P_n(\xi)S_n(\kappa r/R)\,d\mu .
$$
This is a formal coefficient obtained by differentiating the individual kernels. By (L2), for $n>N$ it cancels $P_n(\partial)E^-(0)$.

For each $n\le N$, represent the remaining finite real linear functional $P_n\mapsto P_n(\partial)(E^-+V)(0)$ on the gap harmonics by a spherical harmonic $A_n$ of that degree and gap under the sphere inner product. Choose it antisymmetric, possible because the functional vanishes on the symmetric subspace. The entire regular wave
$$
 U_*(X)=\int_{S^2}e^{i\kappa X\cdot\omega}
                  \sum_{n\le N}(i\kappa)^{-n} A_n(\omega)\,d\omega
$$
is real on real arguments, has just those harmonic derivatives in the gap and no others there, by orthogonality. It and every fixed Cartesian derivative are $O(|X|^{-1})$ at infinity. Indeed the density after differentiation remains a polynomial on the sphere, and integration around each latitude followed by integration by parts in the latitude variable proves the bound as in (U12) of the cited note. If no degrees need correction take $U_*=0$.

Consequently the formal Taylor series of $D_m(E^-+V-U_*)$ vanishes. The rotation operator commutes with Helmholtz, eliminates exactly the untested low azimuthal modes and is skew under harmonic derivative pairing, and the first nonzero term of a Helmholtz jet would be harmonic. The conclusion of §§4–5 of the same note is
$$
                    D_m(E^-+V-U_*)=0                             \tag{L6}
$$
on a small open subset of the wedge. To specify the use of that argument precisely, rescale $X=r Z$, with wave number $\kappa r$ in $Z$. In place of the entire comparison wave there use $U_*(rZ)-E^-(rZ)$, analytic on a neighborhood of zero. Restrict $t$ in that proof to $\Re t>|\Im t|+b_0|t|^2$ with $b_0$ sufficiently large for the fixed transverse derivatives on the bisector to lie within half their common holomorphic radius. The remainder of the comparison wave is then at most $C_\alpha 2^{-l}$ after truncation to degrees below $l$, exactly the estimate used for (U10) there. All estimates for the integrated kernels are unchanged. The logarithmic integral at the critical weight forces zero for every transverse derivative, hence (L6). This local step uses no comparison wave away from its germ.

## 3. Separating the singular compact sources from the regular analytic ball

Identity (L6) extends through the wedge inside $|X|<b$. In the shell $r<|X|<b$ all terms are analytic on the **whole** shell. It is connected, so $D_m V=D_m(U_*-E^-)$ there. Glue the exterior of radius $r$ and the ball of radius $b$ by this identity. The resulting real entire Helmholtz solution $W$ has the exterior form
$$
       W(R_0\omega)=\frac{e^{i\kappa R_0}B(\omega)
                            +e^{-i\kappa R_0}B(-\omega)}{2R_0}
                                 +O(R_0^{-2}).                    \tag{L7}
$$
Here $B=D_m\int e^{-i\kappa\omega\cdot Y}(r/R)\,d\mu$, using the angular rotation at infinity. The two coefficients have the **plus** antipodal relation because of the real cosine kernel. Differentiation in $R_0$ gives the corresponding leading expansion with factors $i\kappa,-i\kappa$ and the same remainder order, by the bounded support. Angular differentiation commutes with the antipodal map.

For completeness, an entire solution of the form (L7) vanishes. Pair $W$ on a large sphere by Green's identity without conjugation with $\Psi(X)=\int e^{i\kappa X\cdot\omega}p(\omega)\,d\omega$ for any polynomial $p$. Its expansion is
$$
    \Psi(R_0\omega)=\frac{2\pi}{i\kappa R_0}
       \left(e^{i\kappa R_0}p(\omega)-e^{-i\kappa R_0}p(-\omega)\right)
                       +O(R_0^{-2})
$$
with the corresponding radial derivative bound, by latitude integration twice, also after differentiating before integration. In the limit the equal-sign exponentials cancel in the Wronskian. The mixed terms give a nonzero constant times
$\int[B(-\omega)p(\omega)+B(\omega)p(-\omega)]\,d\omega=0$.
By changing $\omega$ to $-\omega$ and polynomial density this gives $B=0$. Now $W,\partial_{R_0}W=O(R_0^{-2})$ there. The representation at every fixed interior point by the outgoing free kernel on that sphere tends to zero since both kernel and normal derivative cost $O(R_0^{-1})$. Thus $W=0$.

We conclude in the whole inner ball that
$$
                         D_m(E^- - U_*)=0 .                       \tag{L8}
$$
This step is where $b>r$ was used. If $r$ is not smaller than the available analytic radius, (L8) does not follow by this gluing.

## 4. A condition on the actual trace at the incident frequency

For every smooth Helmholtz solution $T$ near an open part of $u=0$,
$$
      [\Omega^2 T]_{u=0}= [a^2 T_{uu}-a T_a]_{u=0}
                   =\Lambda [T]_{u=0}.
$$
As $\Omega^2$ preserves the equation, the same relation holds for any polynomial in $\Omega^2$ with $\Lambda$ on the right. Apply one further $\Omega$ to (L8), multiply by two and take the trace at $u=0$. It follows that as germs
$$
               p_m(\Lambda) f=
                      p_m(\Lambda)[E-2U_*]_{u=0}.                 \tag{L9}
$$
The right side continues along the escaping real axis. For every bounded interval in $s$ on the final half-tube, each derivative of $Q$ and $U_*$ is $O(1/a)$ as $a\to+\infty$. In the operator $p_m(\Lambda)$ the unique part of coefficient degree $2m$ in $a$ is
$$
                (-1)^m a^{2m}(\partial_a^2+\partial_s^2+\kappa^2)^m,
$$
as is seen by composition and the product rule. All others have degree at most $2m-1$. On the incident term restricted to $u=0$, the operator in parentheses is multiplication by $\kappa^2 d_u^2$. This proves (L5), also after any fixed number of $s$ derivatives. For (L3), the left side of (L5) at $s=0$ is a finite Laurent polynomial in $a$. It is either unbounded or has a limit, whereas the right side stays bounded and has two distinct limit points since $\kappa d_a\ne0$ and $c d_u\ne0$. This proves the theorem.

In particular there is no loss from any finite list of omitted initial degrees. If all tested tail coefficients of $\mathcal L_E$ vanished, (L4) would hold even with $C=0$. Thus at least one is nonzero on every tail. Its full test norm is not just large: for every fixed such $E,r,N$ the best constant in (L4) is infinite. Scaling a sequence of tests gives $\mathcal L_E(P)=1$ and $\|\mathcal HP\|_2\to0$.

## 5. Alternative half-box and reflection-escape versions

There is a useful alternative when the full ball in §1 is unavailable. Keep analyticity at zero but suppose that $E$ continues smoothly from $a>0$ to the planar face on
$$
           0\le a<b_1,\qquad 0\le u<b_1,\qquad |s|<e_1
$$
and solves Helmholtz on the open side, with $b_1>r$. It suffices that the formula for $f$ being tested holds also on a patch $r<a<b_1$ in its own variables, with continuation of $E$ along the positive normal from there as in §1. To test (L3) on this patch, no analytic continuation of the germ of $f$ between zero and the patch is needed. If a statement about the *germ* of $f$ is desired instead, require its actual plane trace real analytic on the intervening open strip.

In fact (L6) continues through the open positive quadrant of that box, as all its terms are analytic there. Apply $\Omega$ and approach $u=0$ in $r<a<b_1$. On this strip the auxiliary compact potential is analytic through the face because the radius exceeds $r$. Thus one has
$$
                 p_m(\Lambda) f=p_m(\Lambda)[E+2V-2U_*]_{u=0}
                                                                    \tag{L10}
$$
on that patch. The right side continues along the positive normal from there and satisfies (L5) since the additional potential has every fixed Cartesian derivative $O(1/a)$ on the tube. For a patch containing $s=0$ this suffices for the same polynomial contradiction. A patch with a different fixed $s$ works with a tube at that $s$. This proves the half-box version. If both the ball and half-box are too small for the specified source radius, neither separation across the spherical shell nor (L10) on a source-free patch is justified by this proof.

For polynomial traces one may also use an escape **component** instead of a prescribed real ray. More generally take a nonzero constant-coefficient polynomial differential operator $T(\partial_a,\partial_s)$ annihilating $f$ with
$$
                 T(i\kappa d_a,i\kappa d_s)\ne0.                  \tag{L11}
$$
In this version use the regular ball (L8), or the portion of (L6) next to a patch in the half-box with $a>r$. Set $Z=E-2U_*$ in the ball version, $Z=E+2V-2U_*$ in the half-box version. Then $D_m(Z-E\circ M)=0$ on the indicated open side. For any local smooth solution of $D_m B=0$, its angular dependence is a sum of modes $|j|<m$ by the ordinary constant-coefficient differential equation in angle away from the axis. Each derivative $\partial_a$ raises the maximum absolute angular order by at most one since $\partial_a=\cos\phi\,\partial_\rho-(\sin\phi/\rho)\partial_\phi$ in the convention $a=\rho\cos\phi$. Thus for $l$ the degree of $T$ one has $D_{m+l}T(Z-E\circ M)=0$ there. The field $T(E\circ M)$ has zero trace on $u=0$, so it continues oddly through that plane by the elementary Dirichlet reflection principle. In the half-box version this requires no prior extension of $E\circ M$. Reflect the identity and add the two fields. The operator $D_{m+l}$ anticommutes with $R_u$, and the reflected zero remains zero. Hence
$$
          D_{m+l}T(Z+Z\circ R_u)=0                               \tag{L12}
$$
in an open neighborhood of that plane. It suffices that this neighborhood be in a single continuation component for $Z$ and its reflection reaching the exterior of a ball with (L1) for $E$. For the half-box use a component outside $|X|\le r$ so $V$ is analytic. All labels concern an actual common branch, not an identification of separate hidden components.

To see the contradiction apply one more $\Omega$ in (L12) and restrict to $u=0$ in the exterior. As $\Omega^2$ commutes with reflection this gives $p_{m+l}(\Lambda)[TZ]_{u=0}=0$. The asymptotic computation for (L5) applies to $TZ$ in place of $E$. For real coefficients the leading coefficient becomes $cT(i\kappa d_a,i\kappa d_s)$, nonzero by (L11). For complex coefficients use separately real and imaginary parts of the operator, at least one satisfying (L11). This argument covers polynomial traces with $T=\partial_a^{q+1}$, and finite exponential polynomials with an annihilator avoiding the incident **tangential** frequency. No escape condition on an $M$ comparison at infinity is needed for (L12).

## 6. The exact atom for a broader analytic trace

The general necessary condition (L5) gives an exact normalization test beyond (L3). For example, suppose the germ of $f$ is represented by
$$
        f(a,s)=\int_{\mathbb R^2}e^{i(\sigma a+\tau s)}
                                               \,d\beta(\sigma,\tau)
$$
with a finite complex measure of compact support. The formula gives the real analytic continuation along the entire normal. For every real $\sigma_0$, (L5) forces the equality of finite measures on the $\tau$-line
$$
 \begin{split}
  (\sigma_0^2+\tau^2-\kappa^2)^m\,
                       \beta(\{\sigma_0\},d\tau)
     =\frac{(-\kappa^2 d_u^2)^m}{2}\big[
       c\,\mathbf1_{\sigma_0=\kappa d_a}\delta_{\kappa d_s}
        +\bar c\,\mathbf1_{\sigma_0=-\kappa d_a}\delta_{-\kappa d_s}
                                                \big].            \tag{L13}
 \end{split}
$$
Indeed insert the representation into (L5). The compact spectral support makes all lower coefficient degrees $O(1/a)$ after division. Multiply by $e^{-i\sigma_0 a}$ and average over $1<a<L$, dividing by $L-1$. The lower-order terms tend to zero, and dominated convergence extracts precisely the slice $\sigma=\sigma_0$ in the leading term. The resulting Fourier transforms in $s$ agree on an open interval, and hence agree globally by compact support. Polynomial density on a compact interval after differentiation at zero gives equality of the measures. In particular the two atoms at the projected incident frequencies must have masses **exactly** $c/2,\bar c/2$ because $d_a d_u\ne0$. The possible zeros of the polynomial multiplier at glancing frequencies do not affect these atoms. Thus a transverse trace consisting of a smooth angular density of plane waves cannot replace the specified incoming atom. No conclusion that the rest of a continuous spectrum vanishes follows from (L13).

The same leading-frequency argument handles a trace $\sum_\sigma e^{i\sigma a} b_\sigma(s)$ with finitely many distinct real $\sigma$ and arbitrary analytic $b_\sigma$. In this case replace the left side of (L13), after taking its Fourier transform in $\tau$, by $(\sigma_0^2-\partial_s^2-\kappa^2)^m b_{\sigma_0}(s)$, with absent coefficients zero. In particular the mode $\kappa d_a$ must occur and satisfy this inhomogeneous equation with the prescribed phase, and likewise at $-\kappa d_a$.

## 7. Application to the actual return (R22)–(R24)

In scaled coordinates the field in **sharp-high.md** is $F=E+V_x$, with $V_x$ the compact real potential (H20). At a physical return (R24), writing $X$ in the $(a,u,s)$ frame and $P$ in model coordinates, the germ is
$$
           E(X)=\delta^{-2}F^b(P+\delta X)-V_x(X) .                \tag{L14}
$$
The pressure/axis construction gives the **actual** planar trace $E(0,a,s)=a^4 b(s)-\delta a^3$ on the central box. Its analyticity follows from the analytic recovery used in §3 of **sharp-high.md**. There $E$ is analytic on a fixed ball, and the small source radius $r$ may be chosen strictly inside that ball before the final $\delta$ is chosen. Alternatively the face formula and continuation on the half-box of width $1/4$ suffice for $r<1/4$. The negative-side support of $V_x$ is inside $|X|\le r$ and its contribution at infinity, with every fixed derivative, is $O(1/|X|)$ by (H20).

The radiation condition in (R22) is the single **complex** one on the exterior sphere. Thus even at such a return before using a true zero on the changed wall, $F^b$ on the sphere exterior is the real part of the given incident wave plus the real part of a complex outgoing field. Its large-distance remainder has all fixed Cartesian derivative bounds of (L1), for instance by a Green representation on a fixed sphere. At an actual fixed point it is the real part of the true physical total on the full new exterior. The constants in (L1) are
$$
       \kappa=\delta,\qquad c=\delta^{-2} e^{ib_{\rm phys}},
       \qquad (d_a,d_u,d_s)=(1/\sqrt2,1/\sqrt2,0)
$$
with $b_{\rm phys}$ the model height of $P$. The incoming amplitude in the original variables is one. The real Poisson integral in (R24) is not an extra outgoing experiment. In (L14) the only subtracted potential is (H20).

The escape required for this application is the positive $a$ ray from $P$ in the real reference fluid, or a component as in (L12). For the radial receiver before modification, the point on that ray at positive distance $t_0$ has $x<0$ and radius strictly greater than $b_{\rm phys}$, while the receiver radius on $x<0$ is less than $b_{\rm phys}$. The unmodified $x<0$ side remains clear of the added positive-side devices. The small changes of (K8) and flattening preserve the ray by the strict local slope at $P$ and compact separation on every fixed intermediate interval, since the bodies are bounded. This is the same clearance used in §7 of **kelvin.md**. The addition of (R21) leaves $H(0,0)=0$ and has support in the fixed local chart. It also leaves the initial positive normal in the true exterior. More generally the theorem applies with (L14) on the escaping component whenever the indicated field and continuation hypotheses hold, without assuming a plane patch on the actual material.

It follows that (L4) fails for the **particular analytic return itself** at the critical weight for every finite tail and every $m$, in particular $m=3$. This conclusion does not use the independent prefix, arc, reflected-wall check, or any nonzero coefficient test imposed on the return. In (H22)–(H23) the exact high-mode cancellation by any $x'$ with the critical weighted bound would give precisely the forbidden representation by Cauchy–Schwarz. The argument allows arbitrary finite modifications of the analytic input's low rows in the sense of the untested degrees. It does not require that the unknown representative obey an a priori smallness bound.

The conclusion is limited to this representation mechanism and the stated geometry. It uses only the local trace and the escaping component, so neither compact support of $g$ in (R22) nor a permanently planar annulus on the actual material enters the proof. It does not show that an arbitrary solution of the one-point Taylor condition (10) admits the stated critical real-source representation. An analytic transversal trace satisfying (L5), obstruction of the second reflection escape, or source radii larger than both accessible regions require separate analysis. No conclusion about arbitrary CB pairs follows here.
