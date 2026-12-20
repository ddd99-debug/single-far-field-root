# Complete real shape derivative test on a finite chambered body

HM author proof, local obstruction on the exposed rim. The first body differs from (W5) only in an arbitrarily narrow **positive** collar of its lower graph. Section 7 gives a second version away from the rim without any auxiliary symmetry, also allowing a noncircular rim. The negative side, hidden fluid, disk, incidence and scale are unchanged. There is no restriction on angular or transverse frequencies of the velocity, its amplitude, its support, or its jets. The theorem uses the actual two quadratures of the pressure. The full three-dimensional angular operator contributes a necessary equation in the proof.

## 1. Result and the finite body

Use wave-body.md for (W5), and the actual meridian coordinates of rim-moments.md with $c=\sqrt a$, $s=\upsilon$,
$$
 x=\big((c+s)^2-(c+\xi)^2\big)/2,\qquad
 r=(c+\xi)(c+s),\qquad (y,z)=r(\sin\phi,\cos\phi).
$$
The physical incident wave is the prescribed unit plane, in these units $e^{iKz}$ with $K=8$. Rotating coordinates and changing length units realizes this configuration at any prescribed positive physical wave number and propagation direction, without a translation or a phase change. Let $h_0(s,\phi)$ be the lower wall of (W5) in these coordinates near the whole rim. The own fluid is $\xi>h_0$. Write
$$
 \sigma=5/2,\qquad \delta(s)=\exp(-s^{-\sigma})\quad(s>0),
 \qquad D(\phi)=1+.05\cos\phi.
$$
Fix sufficiently small $\epsilon>0$. For $0<s<2\epsilon$ replace the wall by
$$
 \xi=h(s,\phi)=(1-\chi(s))h_0(s,\phi)-\chi(s)\delta(s)D(\phi).
 \tag{F1}
$$
Here $\chi$ is one on $s\le\epsilon$, zero on $s\ge2\epsilon$, analytic between, obtained as $b(2\epsilon-s)/(b(2\epsilon-s)+b(s-\epsilon))$, $b(t)=e^{-1/t}$ on $t>0$ and zero otherwise. Elsewhere keep the original wall. Denote this single body by $A$ and reflection $x\mapsto -x$ by $M$.

This is a genuine smooth change, arbitrarily small in each fixed $C^j$ norm as $\epsilon\downarrow0$. Indeed $h_0$ is flat at the rim and the cutoff derivatives of each fixed order grow at most polynomially in $1/\epsilon$ (use the sigmoid in $1/(2\epsilon-s)-1/(s-\epsilon)$, with exponential suppression at the ends). A shift of $\xi$ by $h-h_0$ times a fixed smooth cutoff in $\xi$, identically one in a smaller chart, is an ambient diffeomorphism for small $\epsilon$. The lower graph has $r_s=c+o(1)>0$ and $x=cs+O(s^2)>0$ for $s>0$ there. The gap to the upper graph stays positive. Thus the legal material, full wall and own exterior are connected as before. The hidden chamber, inner disk and both intersection curves are unchanged. For $s>0$ small these wall points are exposed to the unbounded common fluid, and their images $(\xi,s)=(s,h(s,\phi))$ are interior to the own fluid. These assertions follow from $r>a$ and $0<f<g$ on the changed part, using the two graphs of wave-body.md. In particular the reflected evaluation below takes no value from the hidden branch.

The body retains $J$ symmetry ($\phi\mapsto-\phi$). There is no rigid rotation tangent on a patch. On the unchanged parts this follows from wave-body.md. On the inner part of the new positive collar, such an identity would propagate by analyticity to all $0<s<\epsilon$, hence imply formal tangency to the paraboloid at the rim, leaving only rotations about the $x$ axis by the polynomial calculation there. These are impossible since $D$ is nonconstant. On the analytic transition component the same identity would propagate up to its lower end with every derivative. All jets there agree with the analytic extension of the inner formula, again giving the excluded tangency.

Let $U$ be the true total field of $A$, $q_A=\partial_\nu U$ the actual outward pressure. Use $[X,Y]=X_1Y_2-X_2Y_1$ on real pairs, writing complex physical fields as their real and imaginary parts. In a complex continuation of either real component the bracket is extended bilinearly.

**Theorem.** A smooth Helmholtz field $W$ up to the actual own wall, defined throughout an own-fluid neighborhood of this rim, cannot satisfy
$$
                    [W(MX),q_A(X)]=0                              \tag{F2}
$$
on the open collar $X=(h(s,\phi),s,\phi)$, $0<s<s_0$, unless it vanishes in a neighborhood on the fluid side. One may shrink $s_0>0$ throughout.

Consequently the actual projected map $\mathcal L$ of (8), on any nonempty exterior plane patch and for every fixed unit phase, satisfies
$$
        \lambda\mathcal L(A)+\mathcal L'(A)H=0
       \quad\Longrightarrow\quad \lambda=0,\quad H=0
       \qquad(\lambda\in\mathbb R,\ H\in C^\infty(\partial A;\mathbb R)).
       \tag{F3}
$$
Indeed the true Eulerian derivative $V_H$ is outgoing with wall value $-Hq_A$. For a smooth deformation equal to identity far away, differentiability follows from the fixed-domain inverse used in §2 applied to the deformation. The material derivative has zero boundary trace, and subtracting the velocity dotted with $\nabla U$ gives the stated Eulerian trace. Differentiation on interior compact sets gives the homogeneous equation, and the unchanged exterior outgoing operator gives radiation. The projected relation makes $W=\lambda U+V_H$ mirror even on the unbounded common component. The projected difference has zero real Cauchy data there, and its full complex difference is outgoing since the plane is even. Two sequences of radii with $Kr=2\pi j$ and $Kr=2\pi j+\pi/2$ in the radiation expansion kill both far-field quadratures, followed by Rellich and continuation. Hence $W(MX)=-H(X)q_A(X)$ by the trace on the exposed collar. In fact (F2) only uses the transverse real component of that equation. The theorem gives $W=0$ in the own exterior. At infinity the plane forces $\lambda=0$. Then $H q_A=0$, hence $H=0$ since $q_A$ cannot vanish on a wall patch by Cauchy uniqueness. In particular the complete target (10) cannot be reached with any smooth real velocity, even ignoring all its other open faces.

For this particular center, (F3) with $\lambda=1$ and $H=0$ excludes the nonlinear zero itself. This last consequence can also be seen directly by applying the analytic smallness argument in §5 to the zero boundary condition twice. The theorem gives no lower bound on singular values and makes no inference from failure at a single center to failure after general finite displacements.

## 2. True Cauchy data and uniform angular regularity

Write $w=\sqrt r\,U$ in real pairs. On the sector $\xi\ge0,\ s>0$ sufficiently small the model side $\xi=0$ lies strictly in the own fluid. Define
$$
           v(s,\phi)=w(0,s,\phi),\qquad Q(s,\phi)=w_\xi(0,s,\phi).
$$
All functions used on this sector are smooth up to the vertex from inside. The wall value of $w$ is zero, so Taylor in $\xi$ gives
$$
        v=\delta DQ+O(\delta^2),\qquad
        v'=(\delta DQ)'+O(s^{-N}\delta^2),\qquad
        w_\xi(h,s,\phi)=Q+O(\delta),                               \tag{F4}
$$
where prime denotes $s$ differentiation. At the wall $w_\xi$ is a nonzero real geometric multiple of $q_A$ in the sense of a nowhere-zero factor, since the coordinate crosses the wall. The fixed $N$ can absorb any fixed finite number of differentiated powers of $\delta$.

Use real angular Fourier modes (constant, cosines, sines) and denote their order by $m$. We need the following estimate on a fixed small closed rectangle $0\le \xi,s\le R_0$:
$$
            \|w_m\|_{C^j}\le C_j e^{-\tau m}\qquad(j\ge0),          \tag{F5}
$$
with one $\tau>0$. This is a property of $U$, not a hypothesis on $W$ or the velocity. We give the proof because the distance of the model side to the wall has no power lower bound.

First, on the unchanged negative side $h_0(s,\phi)$, $s<0$, and its first $s,\phi$ derivatives extend to a uniform complex strip of the angle with bounds tending to zero faster than any power. To see this put $t=-s>0$ and use $H=x-(r^2-a^2)/(2a)$ from wave-body.md. The wall equation is
$$
 H(\xi,-t)=D_0(\xi,t)^2 M_0/(2a),\qquad D_0=\sqrt{1-r^2}-C,
$$
where $M_0$ is the scalar $M$ of (W5), with $S=-D_0$. For complex $|\xi|\le t^2$ one has $D_0=\gamma t(1+O(t))$, $\gamma=a\sqrt a/C$. Thus the two powers in the real exponents use $D_0$ continued from the positive value, and the oscillatory phase is a real leading term plus $O(t^{2/3})$. The denominator defining $E(r\cos\phi)$ stays nonzero on a fixed small angular strip. The right side and its fixed-order derivatives there are bounded by powers of $t^{-1}$ times $e^{-c_1t^{-1/3}}$. Since $H(0,-t)=0$, $H_\xi(0,0)=-2c$, division by $H(\xi,-t)/\xi$ gives a holomorphic contraction in that disk for small $t$. Its fixed point gives the claimed strip and the derivative bounds follow by implicit differentiation.

Construct a family $S_\lambda$ of **self** maps of the actual exterior, equal to the identity away from the chart. In the rim chart take a smooth cutoff $\zeta(\xi,s)$ equal to one near the vertex and supported close enough that only (F1) with $\chi=1$ or the unchanged negative germ enters. Set
$$
 \phi'=\phi+\lambda\zeta,\qquad s'=s,\qquad
 \xi'=\xi+\big[h(s,\phi')-h(s,\phi)\big]\,\Psi(\xi,s).
$$
On $s>0$ take $\Psi=\psi(\xi/\delta(s))$, with smooth compact support of $\psi$ in $(-2,-.5)$ and $\psi=1$ on $[-1.1,-.9]$. On $s<0$ take $\Psi=1$. At $s=0$ the added shift is zero. The wall is preserved. The perturbation is analytic in $\lambda$ in $W^{1,\infty}$ with norm $O(|\lambda|)$ near zero. On $s>0$ the factor $\delta$ cancels the cost of one $\xi$ derivative, and the $s$ derivative of the cutoff times this factor costs at most a constant times $|\delta'|$. On $s<0$ use the preceding uniform strip. Across $s=0$ the shift is continuous with bounded piecewise first derivatives. These estimates for complex $\lambda$ on a fixed small disk also bound the power series in the indicated norm by Cauchy's formula for the coordinates and their almost everywhere derivatives. For small real $\lambda$ this is a bi-Lipschitz self map, by small Lipschitz perturbation of identity in physical coordinates, preservation of the wall and identity at infinity. The image of the compact connected wall lies in itself and is both closed and relatively open by invariance of domain, so it is the full wall.

On a fixed large truncated exterior the pullback $U\circ S_\lambda$ is analytic for small real $\lambda$ in $H^1$. Here are the operator details. Impose the exact outgoing Dirichlet-to-Neumann operator on the fixed large sphere, with incoming right side from the given plane. The Dirichlet wall is fixed. The weak principal coefficient is $\det(DS_\lambda)(DS_\lambda)^{-1}(DS_\lambda)^{-\top}$, the mass factor is $\det(DS_\lambda)$, and the sphere term is unchanged. These are operator-norm analytic perturbations by the preceding estimates. At zero the direct problem is invertible. For instance on the sphere of radius $R_b$ the outgoing operator has eigenvalues $K h_l^{(1)\prime}(K R_b)/h_l^{(1)}(K R_b)=-(l+1)/R_b+O(1)$ at fixed $K R_b$ by the large-order spherical Bessel expansion. Thus subtracting the positive elliptic form with boundary multiplier $(l+1)/R_b$ and a positive mass leaves a compact perturbation by volume and trace compactness. The kernel is zero by outgoing uniqueness. The inverse for small parameters follows by Neumann series. This argument requires only the real maps for interpreting the pullback in the physical domain.

On the chosen rectangle $S_\lambda$ acts by pure angular translation, even down to the model side. Projection on the angular exponentials therefore multiplies the order $j$ coefficient of the complex field by $e^{ij\lambda}$ for real $\lambda$, hence for the analytic family on a small complex disk. Taking a fixed imaginary $\lambda$ with the growing sign gives exponential decay in absolute order in $L^2$ of the rectangle. This gives the same estimate for real pairs and multiplication by $\sqrt r$. All fixed high Sobolev norms are bounded uniformly in the order by ordinary smoothness up to the actual wall. Interpolating on this fixed rectangle between $L^2$ and $H^{2(j+3)}$ with exponent $1/2$, then embedding, proves (F5) with a common positive exponent.

In particular the Taylor coefficients of $Q$ in $s$ are analytic in $\phi$. We will also use
$$
        |(v-\delta DQ)_m|\le C\delta^{3/2} e^{-\tau m/4}.           \tag{F6}
$$
Indeed the coefficients are bounded both by $C\delta^2$ and by $C e^{-\tau m}$, so take the geometric interpolation. This retains extra smallness in $\delta$ after summing the full angular operator.

## 3. An exact analytic combination at the interior model side

We construct a real-ray function $Q^+$ with holomorphic continuation on $0<\arg s<1.36$, polynomially bounded at zero through the closed sector. The values on the positive real ray are continuous limits for $s>0$. The form will be
$$
       Q^+=Q+i(v'+\mathcal K v),\qquad
       (\mathcal K v)_m(t)=\int_0^t K_m(t,s)v_m(s)\,ds.           \tag{F7}
$$
The auxiliary complex $i$ acts on each real quadrature separately. The kernels can be complex. Their precise diagonal, including the angular operator, matters.

For each angular order $m$ the conjugated equation (M2) is
$$
 w_{m,\xi\xi}+w_{m,ss}+P_m w_m=0,\quad
 P_m=K^2((c+\xi)^2+(c+s)^2)
 +(1/4-m^2)((c+\xi)^{-2}+(c+s)^{-2}).
$$
This follows from the orthogonal meridian coordinates of equal metric factor and conjugation by $\sqrt r$. Use independent complex coordinates $z_1=s+i\xi$, $z_2=s-i\xi$, with $\mathcal P_m(z_1,z_2)$ the substituted potential. On a fixed small bidisk its modulus is bounded by $C(1+m)^2$. We work in a real meridian sector $0\le\arg z_1\le\theta_0=1.46$, $0<|z_1|\le R$, $z_2=\overline z_1$. Take $R$ small compared with $R_0$ and decrease it below as needed, independently of $m$.

For a function $f$ holomorphic around the closed sector including zero, define the exact test $Y$ by
$$
 Y(z_1,z_2)=f(z_1)-\tfrac14\int_{z_1}^{z_2}\int_R^{z_1}
               \mathcal P_m(a,b)Y(a,b)\,da\,db.
$$
Here $a$ stays in the sector and $b$ stays in the disk. Then $4Y_{12}+\mathcal P_m Y=0$ and $Y(t,t)=f(t)$. For the convergence and the integration by parts we give its kernel representation
$$
 Y(z,w)=f(z)+\int_R^z L_m(z,w;\zeta)f(\zeta)\,d\zeta,
$$
where $z,w$ here stand for the independent complex variables. Suppress $m$. The series for $L$ starts with
$$
 L_0(z,w;\zeta)=-\tfrac14\int_z^w\mathcal P(\zeta,b)\,db,\qquad
 L_{j+1}(z,w;\zeta)=-\tfrac14\int_z^w\int_\zeta^z
                \mathcal P(a,b)L_j(a,b;\zeta)\,da\,db.
$$
These follow by changing order along the segment from $R$ to $z$. They are holomorphic in all three variables on disks of radius $2R$. For $M_0=\sup|\mathcal P|/4$ there,
$$
 |L_j(z,w;\zeta)|\le
 M_0^{j+1}\frac{|z-\zeta|^j(|w-z|+|z-\zeta|)^{j+1}}{j!(j+1)!}.
$$
Indeed along the straight segments $|b-a|+|a-\zeta|\le|b-z|+|z-\zeta|$. Integrating in $a$ and then $b$ gives exactly the two factorial gains. The series and its first derivatives on disks of radius $R$ thus cost at most $C_R(1+m)^2 e^{C R(1+m)}$, by the exponential series and Cauchy estimates, with $C$ independent of small $R$. This proves the construction, including path deformation of the $f$ integral within the sector.

At the model side $\partial_\xi Y(t,0)=i f'(t)-2i\int_R^t L_{m,2}(t,t;\zeta) f(\zeta)d\zeta$, with $(t,0)$ denoting the physical $(s,\xi)$ and subscript $2$ differentiation in the second complex variable. Apply the bilinear Green formula to $w_m,Y$ in the sector. The side contribution for $w_m\partial_\nu Y-Y\partial_\nu w_m$ is
$$
 \int_0^R\left(Q_m f-i v_m f'
               +2i v_m(t)\int_R^t L_{m,2}(t,t;\zeta)f(\zeta)d\zeta\right)dt
    =\int_0^R Q^+_m(t)f(t)\,dt-i v_m(R)f(R),
$$
where $v_m(0)=0$, and (F7) holds with
$$
      K_m(t,s)=-2L_{m,2}(s,s;t),\qquad
      K_m(t,t)=\tfrac12\mathcal P_m(t,t).                         \tag{F8}
$$
For the diagonal, only the initial kernel contributes, by the collapsed inner segment in all later terms. The remaining arc and slanted-ray fluxes are integrals of $f,f'$ on the union $\Gamma$ of that arc and ray, including integral terms with $f$ on the same union. Indeed in evaluating $Y$ on either side one may take the path from $R$ to $z_1$ on $\Gamma$, also after differentiating the representation. For each fixed such $f$ the vertex presents no term by boundedness. No data on a fictitious extension of $U$ have entered.

For clarity put $f(t)=1/(t-z_*)$, first for $z_*$ outside the closed sector. Green's identity gives
$$
       C_m(z_*)=\int_0^R\frac{Q^+_m(t)}{t-z_*}\,dt
                       =B_m(z_*),
$$
where $B_m$ is the endpoint contribution and the negative of the two other fluxes. Its formula on $\Gamma$ makes it holomorphic off $\Gamma$ and bounds it by
$$
   C_R(1+m)^2 e^{C R(1+m)-\tau m}
          \big(1+\operatorname{dist}(z_*,\Gamma)^{-2}\big).
$$
Here we used (F5). On $0<\arg z_*<1.36$, $|z_*|<R/2$, the analytic continuation of the side value is
$$
                   \frac{C_m(z_*)-B_m(z_*)}{2\pi i}.              \tag{F9}
$$
Indeed on the positive ray away from the endpoints the upper minus lower Cauchy boundary value is $2\pi i Q_m^+$, and $B_m$ equals the lower value. This jump follows also by subtracting the value at the point from the numerator and integrating the constant term explicitly. The $C^1$ norm of the numerator is bounded by the same exponential and polynomial in $m$ (with a constant depending on $R$) by (F5), (F7) and the holomorphic kernel bounds, using Cauchy estimates on slightly larger disks for a further derivative. Subtracting the value at $\Re z_*$ similarly bounds $C_m$ up to the real side by that norm times $C_R(1+|\log |z_*||)$. The distance to $\Gamma$ on the stated smaller sector is at least a constant times $|z_*|$. Thus (F9) has a fixed power bound at zero.

Choose $R$ small enough that the exponential cost of all these kernel estimates is below $e^{\tau m/8}$ up to a constant independent of $m$. Summing the Fourier series, including all angular orders, gives the desired holomorphic continuation of (F7) for each real $\phi$, with a polynomial bound and continuous real boundary values. This choice also permits summation against (F6). Only the true $U$ needed uniform angular control.

## 4. The first angular contribution

For a single real component suppose $Q(s,\phi)=s^j(q(\phi)+O(s))$, with $j$ any nonnegative integer and the lower coefficient functions zero. Equations (F5)–(F8) give, uniformly in the angle,
$$
 (\mathcal K v)(t,\phi)
   =\delta(t)t^{j+\sigma+1}
       \left(\frac{1}{2\sigma}\mathcal P_0^{\rm ang}(Dq)(\phi)+o(1)\right),
 \qquad
 \mathcal P_0^{\rm ang}=2K^2 c^2+\frac{2}{c^2}(1/4+\partial_\phi^2).
 \tag{F10}
$$
Here the index zero on the operator specifies the vertex, not the zero angular frequency. In detail, (F5) bounds the Taylor error of $Q_m$ by $C_j s^{j+1}e^{-\tau m}$ and multiplication by $D$ only shifts order by one. In the integral (F7) replace $v$ by $\delta DQ$ using (F6), then $Q$ by $s^j q$. The errors after summation are bounded by a constant times
$\int_0^t (\delta(s)^{3/2}+\delta(s)s^{j+1})ds$. The replacement of $K_m(t,s)$ by $K_m(0,0)$ costs at most $Ct\int_0^t\delta(s)s^j ds$ after summation by the same derivative estimates. Now
$$
 \int_0^t\delta(s)s^j\,ds
       \sim \sigma^{-1}\delta(t)t^{j+\sigma+1},
$$
as follows by differentiating the right side, and the first error is negligible. The diagonal multiplier (F8) at zero is exactly half the displayed angular operator. It is real. Neither $v$ nor $Q$ has been replaced by a finite angular projection.

## 5. Real pressure compatibility gives a complex identity

Write $w_W=\sqrt r\,W$ in real pairs. The two normal observations
$$
       F(s,\phi)=w_W(s,0,\phi),\qquad
       T(s,\phi)=\partial_\upsilon w_W(s,0,\phi)
$$
use the coordinate order $(\xi,\upsilon)$, so these lie on a different ray from $(v,Q)$. For fixed real $\phi$ both continue holomorphically in $s$ to the sector $0\le\arg s\le1.36$, $|s|$ sufficiently small, with at most power growth. Here is a direct justification. Use a local physical Helmholtz Green representation in the own fluid with a cutoff equal to one near the vertex. The observation is $X(s)=X_0+sN+O(s^2)$, analytic with nonzero real $N$ perpendicular to the true smooth wall. For real wall sources $Y$ within $C|s|$ of $X_0$ the bilinear squared distance is
$$
            s^2|N|^2+|Y-X_0|^2+O_C(|s|^3).
$$
As $1.36<\pi/2$, this stays off the nonpositive cut with distance bounded below by a positive multiple of $|s|^2$. For the other sources take $C$ large and use the dominant positive real square. The fundamental solution with the continued root, the source derivatives and one observation derivative then obey power bounds on the fixed real integration surfaces. Cutoff derivatives have support separated from the observation. Integration proves the assertion, also with the analytic factor $\sqrt r$. This uses no angular analyticity of $W$.

At a reflected collar point the true value of $w_W$ is
$$
           w_W(s,h(s,\phi),\phi)=F-\delta D T+O(\delta^2).
$$
The segment is in the own fluid since $\xi=s$ and the other coordinate has size at most $1.05\delta(s)$, where the wall graph is flat. By (F2), (F4) and invariance of $r$ under reflection, $[F,Q]=O(\delta)$. If $F$ is identically zero, divide this reflected Taylor expansion by $\delta D$ to get $[T,Q]=O(\delta)$. If $F$ and $T$ are both identically zero, Cauchy uniqueness on the interior surface $\upsilon=0,\ \xi>0$ finishes the theorem. Otherwise set $Z=F$ if $F$ is not identically zero, and $Z=T$ in the other case. The real analytic vector $Z$ is nonzero on a dense subset of the positive cylinder and
$$
            [Z,Q]=O(\delta),\qquad
            [Z,Q^+]=O(s^{-N}\delta)\quad(s>0)                     \tag{F11}
$$
by (F4), (F7) and (F10).

For each fixed real angle the latter bracket is holomorphic with a power bound on $0<\arg s<\theta=1.36$. It must vanish identically. To prove this elementary boundary uniqueness statement, multiply by a fixed power of $s$ to get a bounded function, and use $\zeta=s^{\pi/\theta}$ to map the sector to an upper half-disk. On a positive real interval its boundary modulus is bounded by $C\exp(-c_2\zeta^{-\sigma\theta/\pi})$. Here $\sigma\theta/\pi>1$. A nonzero bounded holomorphic function in the upper half-disk cannot have such values. Indeed for a smaller half-disk of radius $b$ use $((b+\zeta)/(b-\zeta))^2$ and a Möbius map to the unit disk, with a nonzero value at its center. The change of boundary variable has finite nonzero derivative near $\zeta=0$. After rescaling the function to modulus at most one, the circle mean inequality for $\log|f|$ and Fatou's lemma bound the integral of $-\log|f|$ on the positive interval. This contradicts the stated decay. Continuity up to each interior point of that interval suffices.

In particular, taking the boundary values of the zero bracket and separating the auxiliary real and imaginary parts gives
$$
       [Z,Q-\Im\mathcal K v]=[Z,v'+\Re\mathcal K v]=0.
$$
By density of the nonzero set of $Z$ and continuity we have the **actual** identity
$$
          [Q-\Im\mathcal K v,\ v'+\Re\mathcal K v]=0              \tag{F12}
$$
on the full positive cylinder. This step takes account of the possibly complex off-diagonal kernels of (F8).

## 6. The two true phases contradict (F12)

Each nonzero real linear combination of the two quadratures of $U$ is nontrivial near the rim. Otherwise unique continuation to infinity would contradict the corresponding nonzero sinusoid of the unit incident plane with a decaying scattered remainder. Each of these real solutions, being Dirichlet on the actual smooth wall, has a finite nonzero jet at the rim by the boundary argument of rim-moments.md §5. Thus for every such combination the corresponding component of $Q$ has some finite transverse coefficient not identically zero. Indeed if all its transverse coefficients vanished identically, all mixed jets at the circle would vanish, and by (F4) so would all jets of the actual wall pressure there. Dirichlet data and pressure then kill every derivative of the solution by the equation in normal coordinates.

Let $j$ be the least transverse order of the pair, so $Q=s^j(q(\phi)+O(s))$ with a real pair $q\not\equiv0$. Both components of $q$ are analytic by (F5) and even by $J$ symmetry and the true incident wave. In (F12) divide by $\delta$ and use (F4), (F10). The $\delta' DQ$ term paired with $Q$ vanishes exactly. Terms quadratic in $\delta$ up to powers of $s^{-1}$ are negligible. This gives
$$
 0=D[Q,Q']+\frac{s^{2j+\sigma+1}}{2\sigma}
                [q,\mathcal P_0^{\rm ang}(Dq)]
                   +o(s^{2j+\sigma+1}).                            \tag{F13}
$$
The first term is smooth at zero and the indicated exponent is noninteger. Taylor expansion forces the coefficient of that fractional power to vanish. Thus $[q,(Dq)_{\phi\phi}]=0$ or equivalently
$$
                    \partial_\phi\big(D^2[q,q_\phi]\big)=0 .
$$
Evenness gives zero for the constant at $\phi=0$, so $q$ has constant real direction on every interval where it is nonzero. Analyticity propagates one such real line through all its zeros. Rotate the two real quadratures by a constant orthogonal matrix to have
$$
        Q_1=s^j(q_1+O(s)),\qquad Q_2=s^l(q_2+O(s)),\qquad l>j,
$$
where both leading functions are analytic and not identically zero, and $l$ is finite by the preceding true-field argument.

Finally use (F12) again, with (F10) at each component's own order. After division by $\delta$ the term $D[Q,Q']$ now leads with
$$
                   D(l-j)q_1 q_2\,s^{j+l-1}.
$$
The angular correction costs $O(s^{j+l+\sigma+1})$ and all products containing two exponentially small factors before division have zero Taylor series. Since $q_1 q_2$ cannot vanish identically by analyticity, this is impossible. This proves the theorem and (F3).

The result applies at a fully specified smooth, nonaxisymmetric body with a hidden chamber. It also explains why a one-real-phase illumination alone would not support the proof, and why a real velocity cannot be replaced by two unrelated complex boundary inputs. No extension across an unknown zero wall or identification inside the hidden common fluid occurs. The obstruction uses this positive collar and does not decide the general existence of a legal mirror pair.

## 7. The same test away from the rim, without $J$, on a second actual geometry

There is a version preserving **both** (W5) germs at the rim and placing the entire obstruction strictly inside a smooth exposed face. It does not require any parity of the body or pressure. In particular the circularity or even the detailed form of the visible rim is immaterial to this version.

Take a small $s_*>0$ and put $t=\upsilon-s_*$. Replace $\xi=h_0$ only on $|t|<s_*/3$, using the same flat cutoff transition as in §1, by the following formula on $|t|\le s_*/6$:
$$
 \xi=h=-\delta(|t|)D_*(t,\phi),\qquad
 D_*(t,\phi)=D_0(\phi)+|t|^{1/4}D_1(\phi),\quad
 D_0=1+.05\cos\phi,\qquad D_1=1+.08\sin\phi .
 \tag{F14}
$$
Set $h=0$ at $t=0$. This is smooth there, with all jets zero. Choose $s_*$ sufficiently small that $0.8<D_*<1.5$ and the arguments below apply. Interpolate to the old $h_0$ with cutoff one on $|t|\le s_*/6$, zero on $|t|\ge s_*/3$. By flatness of $h_0$ at the old rim the modification again tends to zero in each fixed $C^j$ norm as $s_*\downarrow0$. It preserves both graph inequalities, the hidden chamber, exposure and positive separation of the image of the new central ring from the wall. In particular the image $\xi=s_*,\upsilon=0$ of $t=0$ is strictly inside the own fluid. The analytic components adjacent to the new ring are formally tangent there to the same paraboloid $\xi=0$. The previous rigid-vector-field argument and the analytic transition argument exclude every patch of rotational tangency. The $\sin\phi$ term breaks $J$. Here the competitor remains $MA$, and the half-turn relation with $MJ A$ is no longer inferred.

For this geometry the conclusions (F2)–(F3) hold using **only** $0<t<t_0$ on this annulus, with $W$ required locally near the reflected ring. More generally this proof applies to any legal completion of the small two-sided ring neighborhood (F14) for which that side is exposed and the reflected ring is strictly in the own fluid. There is no assumption on angular regularity elsewhere.

Here are the details of the adaptations. Use $t$ instead of $s$ in the calculation and change $c+s$ in the potential to $c+s_*+t$, leaving $c+\xi$ as it was. The angular shift in §2 is supported in the new annular chart. Take $\Psi=\psi(\xi/\delta(|t|))$ on **both** sides, with support of $\psi$ in $(-2,-.5)$ and value one on $[-1.5,-.8]$. This map has exactly the same analytic $W^{1,\infty}$ bound, since the extra derivative of $|t|^{1/4}$ is multiplied by $\delta(|t|)$. No negative-side strip argument is needed. Thus (F4)–(F9) hold with these replacements, using the positive ray $t>0$, and with $D_*$ in place of $D$. The normal observations are now
$$
      F(t,\phi)=w_W(s_*+t,0,\phi),\qquad
      T(t,\phi)=\partial_\upsilon w_W(s_*+t,0,\phi).
$$
They are analytic through $t=0$ since the reflected ring is interior. The same bracket argument in §5 gives (F12) if $W$ is nonzero. The Taylor expansion at reflected points, now at fixed positive clearance, uses $F-\delta D_*T+O(\delta^2)$.

For the new potential let
$$
 P_*^{\rm ang}=K^2(c^2+(c+s_*)^2)
       +(c^{-2}+(c+s_*)^{-2})(1/4+\partial_\phi^2).
$$
If $Q=t^j(q+O(t))$ the more precise version of (F10) is
$$
 \mathcal K v=\delta(t)t^{j+\sigma+1}
  \left(\frac{P_*^{\rm ang}(D_0 q)+t^{1/4}P_*^{\rm ang}(D_1 q)}
                         {2\sigma}+O(t)\right).
$$
Indeed the coefficient and kernel replacement errors in §4 cost $O(t)$ relatively to the displayed common factor, and for $b=j,j+1/4$ the integral of $\delta(s)s^b$ up to $t$ equals $\delta(t)t^{b+\sigma+1}/\sigma$ with relative error $O(t^\sigma)$ by differentiating and integrating. Formula (F6) still applies since $D_*$ has only orders zero and one, uniformly bounded.

Divide (F12) by $\delta D_*$. The derivative of that entire scalar cancels in the determinant. Thus
$$
 0=[Q,Q']+
 \frac{t^{2j+\sigma+1}}{2\sigma D_*}
    \left([q,P_*^{\rm ang}(D_0 q)]
          +t^{1/4}[q,P_*^{\rm ang}(D_1 q)]+O(t)\right).
$$
The first term is smooth. The exponents $2j+7/2$ and $2j+15/4$ are distinct and nonintegral, with no integer between them. The first angular bracket vanishes by Taylor expansion, then so does the second. This gives the two identities
$$
                  D_i^2[q,q_\phi]=C_i\quad(i=0,1)
$$
for real constants $C_i$. The ratio $D_1^2/D_0^2$ is nonconstant. Thus both constants vanish without parity. The constant real direction and the contradiction from the next independent pressure component follow as in §6, since $D_*$ stays positive. This proves the entire assertion for (F14).

For an explicit further variation one can change the visible rim to a noncircle while leaving this annulus fixed. Let $\omega(\phi)=(\sin\phi,\cos\phi)$, $\gamma(\phi)=(a+\eta\cos(2\phi))\omega(\phi)$ for small nonzero real $\eta$, and $n(\phi)$ its outward planar unit normal. In a sufficiently narrow neighborhood of $r=a$ send
$$
       (a+y)\omega(\phi)\longmapsto\gamma(\phi)+y n(\phi),
$$
keeping $x$ unchanged. Interpolate the displacement to zero on a slightly larger radial neighborhood with a smooth cutoff analytic on each open transition. Choose this support to miss the changed annulus and its reflected set, and the inner circle. For fixed support this is a small $C^1$ perturbation of identity for sufficiently small $|\eta|$, a smooth ambient diffeomorphism commuting with $M$. It preserves the topology of all components and the mirror-plane orthogonal crossing of the two walls at the new rim. Indeed it takes the old unit radial tangent to the new planar normal there, with the remaining planar tangent perpendicular to it. The material pair retains the same strictly positive hidden volume and nonzero difference volume (the latter can change in magnitude).

To check absence of a rigid rotation patch here as well, consider first the transformed lower sheet in the central band. Formal tangency at the rim would give exact polynomial tangency on the model $x=y+y^2/(2a)$, $u=\gamma+y n$. A rigid field has the form $(p+b\cdot u,\ q-bx+\omega_0 J_0u)$ with $J_0$ planar rotation by $\pi/2$. Taking the scalar product with $(1,-(1+y/a)n)$, the cubic term first forces $b\cdot n=0$ at every angle, hence $b=0$. The linear and constant terms give $n\cdot(q+\omega_0J_0\gamma)=0$, $p=0$. No nonzero planar rigid field is tangent everywhere to this closed noncircular curve, since its one-parameter orbits would be lines or circles. Analyticity up to each side and the transition argument of §1 propagate a proposed patch to this contradiction or to unchanged parts. To avoid applying the lower-rim argument to the upper sheet, localize the planar map additionally in $x$ by an even smooth cutoff identically one near $x=0$ and zero outside a fixed slightly larger band which misses the upper sheet over the radial support. Narrow the radial support first so that the lower sheet remains entirely inside the unit-cutoff region. This retains all the preceding properties and leaves the upper sheet unchanged.

Thus (F14) tests a genuine distant-face obstruction under a broken auxiliary reflection, independently of the mixed-rim angles or the structure of the other chamber. It uses a deliberately chosen nonanalytic annular germ. It does not assert that every exposed face contains such a germ.
