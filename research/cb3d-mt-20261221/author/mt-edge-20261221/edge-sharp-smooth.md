# Finite scale profiles cannot be hidden by analytic smoothing at the seam

This is an exclusion for the actual matched wall. Its main hypothesis is that the wall comes from the indicated smoothing of a finite dictionary of Fourier profiles. The smoothness of the coefficients at zero of each reference profile by itself is not the hypothesis. The additional all-mode tail discussed in §6 is not covered.

## 1. Scope and physical terminal steps

Use the physical mirror problem of **edge-sharp-pole.md** §1 with its single transverse circular seam, two connected visible faces forming with that seam the full finite boundary of the unbounded common fluid, and original plane with direction perpendicular to the axis of the circle. Let $X(A,U,\theta)$ be a real analytic rotationally equivariant graph chart near the circle, with $X(0,0,\theta)$ on the seam. Assume at $A=U=0$ that $X_A$ and $X_U$ are positive multiples of the outward normals to the two walls, respectively. The $A$ wall has graph coordinate $A$ over $(U,\theta)$ and is exposed for $U>0$. We consider orthogonal crossings, and require the true transverse pressure slope not to vanish anywhere on the seam. Tangential speed along either wall may be chosen separately. The pressure itself vanishes there at a match by the two transverse tangent planes. In particular the model is that of (AR3a),(AR4) of **airy-collar.md**, for all $N\ge1$ when the indicated pressure jets are set. The proof uses the complex slope, and needs no single nonvanishing real projection on the whole seam.

**A rotational patch of this face is forbidden.** For nonzero winding of the normalized pressure slope, the short independent proof is **edge-sharp-pole.md**, §4. For arbitrary winding, one can instead use the original nonaxial result R193 and the estimate in HT **one-patch.md**, §2 (the nonaxial part). Here are the interfaces independent of the action in the older half-turn template. Analyticity of the whole open face follows from the true interior field on the opposite side by **edge-sharp-arc.md**, §1. A rotational patch carries rotation tangency through the entire analytic face. Its rotation orbits at fixed positive $x$ cannot hit the seam, hence stay on that face. The other face is rotational because the mirror commutes with rotation. The common end is then rotational, with a piecewise smooth Lipschitz Dirichlet boundary and the true common outgoing scattered solution. Center at the circle center. For azimuthal order $m$, the projected incident field on a containing ball is $O(D^{|m|}/|m|!)$ in each fixed derivative norm by its exponential series. Projection commutes with the fixed exterior Dirichlet solver on this end. The estimate of HT **one-patch**, §2, using the truncated exterior at a sphere, the real form bound of the outgoing spherical Dirichlet-to-Neumann map, compactness and uniqueness, gives this same bound on a larger fixed sphere for the scattered part and its radial derivative. The spherical Green formula gives for the centered far-field coefficients
$$
        |f_{jm}|\le C D_1^j D^{|m|}/((2j+1)!!\,|m|!).
$$
Here the second factorial bound is from the regular Bessel radial factors and their derivatives on that sphere. This is the sufficient direction of R193 in its exact setting: the measured column has the original legal smooth realizer and the line is not parallel to the incident direction. R193 applies to the smooth realizer, with no smoothness inference for the envelope. It gives uniqueness, contrary to the two different transverse realizers. This terminal step also removes any winding hypothesis after the rotational conclusion of **edge-sharp-band.md**, §3 or **edge-sharp-pole.md**, §§3,5 under the same global hypotheses.

## 2. A holomorphic sector for every angular coefficient

Suppose there is a match, and denote the true graph by $A=G(U,\theta)$. For any fixed $\psi<\pi/2$, with a sufficiently small $r_0$, this graph extends in $U$ to
$$
             0<|U|<r_0,\qquad |\arg U|<\psi                    \tag{S1}
$$
holomorphically, uniformly for real $\theta$, and is $O(|U|^2)$ there. In particular every Fourier coefficient extends with this same bound uniformly in the frequency. No Taylor remainder at the edge is assumed.

Indeed choose the total field of the opposite wall, evaluated in the above chart. It vanishes on the exposed face by equality of the totals on the visible fluid. At each seam point its first jet vanishes, and its quadratic term is $c(\theta) A U$, where $|c|\ge c_0>0$. To see this use equality of all one-sided derivatives by limits from the common fluid, divisibility of the quadratic by the two independent tangent planes, and the nonvanishing transverse derivative of the pressure. The complex field in this argument is the actual total, not its angular projection.

In (S1), for $A=tU$ with $|t|\le c_1$ sufficiently small, the field extends holomorphically and, after division by $U^2$, equals $c(\theta)t+O(|U|)$. The imaginary-normal-time proof at the end of **edge-sharp-sparse.md**, §3 following (A6), gives this fact. It only uses the fixed-order Taylor expansion there, not (A2) or the dyadic polynomial estimates. Here the $U$ direction is the real normal of the opposite wall at the seam point, with bounded positive speed. The disks for the wave evolution have real normal height at least $c_2|U|$ and tangential radius $O(|U|)$ inside that true fluid. The complex tangential shift is $O(c_1|U|+|U|^2)$. The constants are uniform by compactness of the circle. Rouché on the fixed $t$ circle gives a unique small root holomorphic in $U$ with $t=O(|U|)$. On positive $U$ this is the actual graph divided by $U$, since the latter has the required real trace and is $O(U)$. Integration in real angle proves the last assertion.

We record the uniqueness fact used at the end. A bounded holomorphic function on (S1) that is $O(\exp(-c/U^\alpha))$ on positive real $U$, with $\alpha>1$ and $2\psi>\pi/\alpha$, vanishes. To see this, on each annulus at scale $r$ use the two-constants theorem from the slit $[r,2r]$ into a slightly larger annular sector. The harmonic measure of the slit has a positive minimum on the closed middle arc at radius $3r/2$ of any strictly smaller sector, by scaling, positivity and boundary continuity. Thus the same rate with smaller $c$ holds throughout that smaller sector. Choose its aperture still greater than $\pi/\alpha$, and then restrict to a sub-sector where $w=U^{-\alpha}$ maps to a sector of opening strictly between $\pi$ and $2\pi$. On the whole vertical line $\Re w=d$ for sufficiently large $d$ the transformed function decays as $e^{-c|w|}$. Its vertical Laplace integral with factor $e^{tw}$ is independent of $d$ for $|\Im t|<c/4$ by contour shifting, and is zero for real $t$ near zero by sending $d$ to infinity. Analytic continuation and injectivity of the Fourier transform on one vertical line give zero.

## 3. The family being excluded

Parametrize the raw surface near the seam on a unit sphere with $\ell$ the coordinate along its polar axis and $\theta$ the longitude. Write $u=c_0'\ell$ with $c_0'>0$. The raw embedding there is
$$
     p_H(\ell,\theta)=X(H(u,\theta),u,\theta),\qquad
 H(u,\theta)=a(u)\sum_{|n|\ge n_0} e^{in\theta}
                 B_n\cdot\Phi(|n|u),                       \tag{S2}
$$
where $n_0\ge1$, $\Phi$ is a fixed real vector of finitely many smooth compactly supported profiles off zero, $a$ is analytic with $a(0)\ne0$, $B_{-n}=\overline{B_n}$, and the coefficients are bounded. We need $H$ smooth and flat on the seam and only the stated formula on the positive side. The global raw embedding off that collar can be arbitrary smooth. Apply the positive normalized spherical kernel
$$
  S p(\alpha)=
   \frac{\int_{\mathbb S^2}e^{-|\alpha-\alpha'|^2/(4\sigma)}
                     p(\alpha')\,dS(\alpha')}
        {4\pi\sigma(1-e^{-1/\sigma})},\qquad
      \sigma=\varepsilon e^{-1/|\ell|^\mu},\quad\varepsilon,\mu>0 ,
                                                               \tag{S3}
$$
with unchanged seam values. We require only that the resulting physical wall have the properties in §1. The claim is that it cannot match. This covers (AR13) used alone with (AR21), including either $\mu=2$ or $\mu=1/2$.

Here are precise estimates on regraphing. Define
$$
     M(r)=\sup_{0<u\le r,\ \theta}|H(u,\theta)|,\qquad
     R=(1+\eta)r,\quad 0<\eta<1/10 .
$$
We can use the following bounds uniformly at any $U$ with $c_3r\le U\le(1+\eta/3)r$, for a fixed $c_3>0$, and for small enough $r$. Constants may depend on $\eta,c_3$. Extend $X(0,u,\theta)$ to a smooth rotational map on the sphere, taking a cutoff outside the collar. Denote this map by $p_0$ and the local regraph of $S p_0$ by $G_0(U)$. It is independent of angle, and its parametrization has base coordinates $(U_0(u),\theta)$ with $U_0(u)-u$ flat. Indeed rotational and meridian reflection symmetry give the unchanged angular coordinate, and the smooth change of all the fixed-order jets is flat by the kernel estimate below. Write
$$
     \mathcal F(Y)=A(Y)-G_0(U(Y)),\qquad
     \alpha_0=\big(U_0^{-1}(U)/c_0',\theta\big)
$$
in latitude-longitude notation. Then
$$
  G(U,\theta)-G_0(U)
     =D\mathcal F(S p_0(\alpha_0))
              S\!\left[X_A(0,u,\theta)H(u,\theta)\right](\alpha_0)
       +O(M(R)^{3/2})+O(e^{-r^{-4}}).                      \tag{S4}
$$
A smooth rotational cutoff on the term in brackets is implicit. In the linear term we may restrict the integral to $|u'-U|\le\delta r$ for any sufficiently small fixed $\delta>0$ at the same tail cost. This term preserves angular frequency exactly.

To justify the estimates, on points at chord distance at least $c r$ the normalized kernel and any fixed derivatives have mass bounded by a polynomial in $r^{-1},\sigma^{-1}$ times $e^{-c' r^2/\sigma}$. This is smaller than $e^{-r^{-D}}$ for every fixed $D$ for small $r$. On the remaining neighborhood a change to a smoothly rotating frame at the evaluation point moves directional derivatives onto the integrand for fixed $\sigma$. The kernel has first absolute moment $O(\sqrt{\sigma})$, also for any fixed number of logarithmic $\sigma$ derivatives by the exponential integral and normalization. Derivatives of $\log\sigma$ cost fixed powers of $r^{-1}$. This proves flat error for $S p_0-p_0$ and similarly for $S p_H-p_H$, in all fixed derivative orders.

For the sharper estimate, use concentric neighborhoods of this point of size small multiples of $r$ so that $0<u'<R$ throughout. Here $p_H-p_0= X_A H+O(M(R)^2)$. Its first derivative is $O(M(R)^{1/2})$ on a slightly smaller neighborhood, by a difference quotient with step $M(R)^{1/2}$ and the uniform second derivative bound. This step is admissible by flatness, with the zero case immediate. The smoothed difference has size $O(M(R))+O(e^{-r^{-5}})$ and first derivative $O(M(R)^{1/2})+O(e^{-r^{-5}})$. For the latter use the preceding rotating-frame bound, with the additional fixed powers of $r^{-1}$ times $M(R)$ absorbed by flatness. The true inverse base point differs from $\alpha_0$ by $O(M(R))+O(e^{-r^{-5}})$ by the uniform inverse chart bound. In $\mathcal F(S p_H)$ the pure base value is identically zero. Its first derivative is therefore $O(M(R)^{1/2})+O(e^{-r^{-5}})$. The cost of substituting $\alpha_0$ for the true point and Taylor expansion there gives (S4). The linear operation commutes with rotations on the angle of the input scalar $H$, by equivariance of the two vector factors, the kernel, and the restriction in latitude. This proves the claim about frequencies.

## 4. A finite sequence of continuations

For $n>0$ let $t=n U$. We need only $n$ comparable to $1/r$ and $t$ in a fixed positive compact interval. Write $V(t)$ for the linear span of the real profile vectors $\Phi(s)$ for $0<s\le t$, also using its complexification. This increasing family has at most $\dim\Phi$ strict increases. It is left continuous for $t>0$ by continuity of the profiles and closedness of subspaces in finite dimension. Thus with a finite list
$$
                  0<\tau_1<\cdots<\tau_J
$$
it is zero for $t\le\tau_1$, and is $V_j$ for $\tau_j<t\le\tau_{j+1}$ with $\tau_{J+1}=\infty$. Denote the zero space by $V_0$. If there are no increases the proof follows directly from (S4). Fix an upper bound $A>\tau_J$ for the positive supports. Only
$$
         \tau_1/r\le n\le A/r
$$
can contribute at $U=r$. For a given such $n$ we work through the increases with $\tau_j\le nr$. All the samples below then have $c_3r\le U\le(1+\eta/3)r$ with one fixed $c_3>0$.

Set $D_r=M(R)^{3/2}+e^{-r^{-4}}$, $b_{j,n}=|\operatorname{proj}_{V_j} B_n|$ with $b_{0,n}=0$. For real $t$ in an interval
$$
                   \tau_j-d_j\le t\le\tau_j-\xi_j ,
$$
with $0<\xi_j<d_j<\tau_j/4$ fixed, (S4) gives
$$
                |G_n(t/n)|\le C(b_{j-1,n}+D_r).            \tag{S5}
$$
Indeed restrict the linear integral to a smaller latitude neighborhood so that $0<nu'\le\tau_j$. All those profile vectors lie in $V_{j-1}$. The other frequency components cannot contribute to this linear term. The mean $G_0(U)$ of the auxiliary base in (S4) has no such nonzero Fourier modes.

Choose a number $\kappa<1$ as near to one as desired, the same for all jumps. Then we can choose $\xi_j$ small and $e_j>0$ small so that
$$
     |G_n(t/n)|\le C (b_{j-1,n}+D_r)^\kappa,\qquad
                        \tau_j\le t\le\tau_j+e_j .          \tag{S6}
$$
Indeed by §2 the functions are uniformly bounded holomorphic in the disk in the $t$ plane about $\tau_j-\xi_j$ of radius $d_j/2$, taking $d_j$ small enough. Use the two-constants estimate on this disk slit along the left radius, a subset of (S5). Its harmonic measure tends to one from the right near the tip: squaring maps the right half-disk to the slit disk after scaling and translation, and on the straight diameter the ordinary Dirichlet boundary value is one near the origin. This proves (S6). The choice can also ensure $e_j<\eta\tau_j/4$ and that the next jump lies a fixed distance past the samples.

Take finitely many $t$ in $(\tau_j,\tau_j+e_j)$ which together with $V_{j-1}$ generate $V_j$. At each such point the linear term for the $n$ coefficient in (S4) is
$$
            a(t/n) B_n\cdot\Phi(t) +o(1)b_{j,n}
                             +O(e^{-r^{-4}}).                 \tag{S7}
$$
For this assertion restrict the latitude integration to a fixed sufficiently small multiple of $r$, so only $V_j$ occurs. On the $n$ input alone its size is $O(b_{j,n})$ and its first derivative is $O(n b_{j,n})$. The kernel first moment and the flat shift $U_0^{-1}(U)-U$ therefore give $o(1)b_{j,n}$ uniformly. The scalar factor from applying $D\mathcal F$ to $X_A$ tends uniformly to one by the base chart, since $D A(X_A)=1$ and $D U(X_A)=0$. This gives (S7), including possible zero values of $b_{j,n}$.

By finite-dimensional linear algebra, $a(0)\ne0$, (S6) and (S7), absorbing the $o(1)$ term for small $r$,
$$
   b_{j,n}\le C\left(b_{j-1,n}+(b_{j-1,n}+D_r)^\kappa+D_r\right).
$$
The constants depend on the finite dictionary and chosen samples but not on $n,r$. Induction yields $b_{j,n}\le C D_r^{\kappa^j}$ for the jumps reached. The same reasoning applies to the conjugate frequencies. This argument does not require the profiles to be independent on one common initial subinterval.

## 5. Iteration and the obstruction

Choose $\kappa$ so close to one that $(3/2)\kappa^J>1.4$, and take $\eta=1/100$ in the preceding proof. Summing the $O(r^{-1})$ possible modes of $H(r,\theta)$ and using (S2) gives
$$
     \sup_\theta |H(r,\theta)|
          \le C r^{-1}\left(M((1+\eta)r)^{1.4}
                            +e^{-\kappa^J r^{-4}}\right).
$$
Use uniform flatness of $M$ to absorb $Cr^{-1}$ into the excess exponent of $M((1+\eta)r)$ over $1.3$, and take the supremum over $0<u\le r$. For small enough $r$ this yields
$$
           M(r)\le M((1+\eta)r)^{1.3}+e^{-c r^{-4}} .
$$
Along $r_j=r_*(1+\eta)^{-j}$ it follows that $M(r_j)\le e^{-d r_j^{-2}}$ for some $d>0$. For example choose $r_*$ small and $d=10r_*^2$. The initial bound holds by flatness. At each step $1.3/(1+\eta)^2>1$ leaves enough margin to absorb the last term for $r_*$ sufficiently small. Monotonicity gives the estimate for all smaller radii with a reduced constant.

By (S4) the actual angular coefficients $G_n$ for $n\ne0$ therefore decay as $O(e^{-c/U^2})$ on the positive real ray, since the linear integral is bounded by $CM((1+\eta)U)$ plus its negligible tail. Section 2 at $\psi>\pi/4$ kills every such coefficient. The true graph is rotational on the open positive collar, which §1 excludes.

## 6. Limits

The estimate is not an inference from finite-rank Taylor data. It uses the actual (S2) before the very narrow averaging in (S3), including the fact that its linearized angular channels can be isolated. The exponent $\mu$ in (S3) can be arbitrarily small but fixed and positive. In particular reducing it below one does not by itself avoid this obstruction. Adding a general all-frequency analytic-on-the-open-face term after smoothing with uncontrolled flat contact at zero can invalidate (S5). If that extra term has a known bound $O(e^{-c/U^2})$ in the **final graph**, the same proof works by replacing $e^{-r^{-4}}$ throughout by $e^{-c' r^{-2}}$ and taking the iteration exponent in §5 strictly between one and two. There is no claimed conclusion here for a term of arbitrary smooth flatness with no such rate.
