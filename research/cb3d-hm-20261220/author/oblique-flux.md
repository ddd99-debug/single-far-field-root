# A true matching pole forces unstable complex frequencies nearby

HM author proof. We continue oblique-edge.md and oblique-poles.md, with their weak forms, geometry and normalizations. We do not assume algebraic or geometric simplicity. The operative extra hypothesis beyond (O4) here is smoothness at the whole rim of the mixed total as a true own-wall field, a necessary condition for physical matching.

## 1. Statement

At a real positive frequency $k$ let the actual mixed total $U=p+v$ of oblique-edge.md be the restriction near every rim point of a smooth Helmholtz solution up to the extended smooth true Dirichlet graph, with zero trace on that extended graph. We keep the unit incident plane tangent to the mirror. In particular this holds at any genuine match in that geometry. As in (E1), $V=U_x$ is then a nonzero oblique kernel vector and $\zeta=V|_f$.

1. On **any entire inner collar** of the rim, no matter how thin, the real differential (E12) is onto $\mathbb C^N$ for any finite linearly independent family of $N$ smooth real edge densities. The real velocities used have compact support strictly within that collar. They can leave all rim jets unchanged. At a true match this gives $2N$ independent real rows. The general test alone gives the lower bound $N$. In the paired geometry the collar can lie in the annular wall $\Gamma_-$, fixing the outer envelope and $\beta$. This changes $T$.
2. For every nonzero member $\psi$ of the **bilinear transpose** kernel at $k$, $\psi_x$ is a singular test field $Z_b$ for a nonzero smooth complex density $b$ of (E5). The resulting shape coupling against the physical column $V$ is onto all complex rows simultaneously, over real velocities in the collar.
3. There is a real, compactly supported collar velocity $h$ such that at the real graphs $f+t h$ for all sufficiently small $t>0$ the outgoing oblique problem (P1) has a nonzero solution at a frequency $k_t$ with
$$
             \Re k_t>0,\qquad \Im k_t>0,\qquad k_t\longrightarrow k.
                                                                    \tag{F1}
$$
The result concerns the auxiliary homogeneous graph problem at complex frequencies. It does not replace the physical real-frequency problem with a different experiment.

If $J$ symmetry is imposed as in the prompt, use the even sector and independent even densities, and take paired velocities. The conclusion applies in that sector. The theorem gives a necessary obstruction to a match. A separate exclusion of (F1) on a neighborhood of a graph would exclude a match there. The theorem does not assume or prove such a separate exclusion.

## 2. The second singular coefficient and its sign

Use $(\ell,S,x)$, the transverse $(r,\theta)$, angle $\alpha=3\pi/4$, and normalized $\phi=\sqrt{2/\alpha}\cos(\lambda\theta)$, $\lambda=2/3$, of oblique-edge.md §2. For any smooth complex $b$ on the rim, $Z_b$ has the stronger expansion
$$
 Z_b=b\,r^{-\lambda}\phi
      +b\,r^{1-\lambda}P_1(\ell,\theta)
      +c_b(\ell)r^\lambda\phi
      +r\,v_b(\ell,\log r,\theta),                                 \tag{F2}
$$
where $P_1$ is real, $c_b$ is smooth and the strip remainder has the bounds in (E2).

Indeed applying the physical operator to $b r^{-\lambda}\phi$ away from the edge, the terms of order $r^{-1-\lambda}$ are $b r^{-1-\lambda}$ times a real smooth function of $\ell,\theta$. Only one transverse derivative with a bounded coefficient, or two transverse derivatives with the linear part of a second-order coefficient, contribute. Mixed derivatives involving $\ell$ have vanishing cross coefficient at the rim because the metric is the identity there. Thus derivatives of $b$ contribute only at order $O(r^{-\lambda})$ or lower magnitude. Cancel the leading residual by solving the angular equation for $P_1$ with operator $\partial_\theta^2+(1-\lambda)^2$ and the same homogeneous Neumann and Dirichlet endpoints. This is uniquely solvable since $1-\lambda=1/3$ is not an angular exponent. Use the same radial cutoff as in (E5). The correction has finite energy and the remaining load is $O(r^{-\lambda})$, square integrable with any fixed number of tangential derivatives. The proof of (E2) now applies to the finite-energy remainder, with this additional $L^2$ load. In detail its weak equation holds also up to the edge by the graph-zero angular Hardy bound of §3 there or by cutting off finite-energy tests. In the energy, angular difference quotient and weighted annulus estimates one keeps the corresponding $L^2$ norms of the load and its tangential derivatives. The logarithmic strip calculation is unchanged. This proves (F2).

The imaginary outgoing power gives
$$
        2\lambda\,\Im\int_{\partial D}\bar b\,c_b\,d\ell
          =\frac{k}{32\pi^2}\int_{S^2}|F_{Z_b}(\omega)|^2\,d\omega
          >0\qquad(b\ne0).                                         \tag{F3}
$$
Indeed apply the imaginary Green identity to $\bar Z_b\partial_\nu Z_b$ outside a tube. The hemisphere power is half the full FF4 power. At the inner tube the transverse outward derivative has leading part $-\partial_r$. The two powers $\pm\lambda$ give the flux $-2\lambda\Im\int\bar b c_b$ by the angular normalization. Among the first two terms of (F2), all flux products involving only transverse derivatives are real because their angular amplitudes are real multiples of the same $b$. This includes the possibly large order $r^{1-2\lambda}$ terms from geometry. The tangential flux coefficient is $O(r)$ and the surface measure has factor $r$, so the terms with derivatives of $b$ tend to zero as $O(r^{2-2\lambda})$. The $r v_b$ remainder contributes zero in the averaged annular limit by the volume estimates of (E6). A nonzero $b$ yields nonzero far field by Rellich, propagation and the non-$H^1$ singular part. This gives strict positivity.

On the Dirichlet graph $\theta=\alpha$ the physical $x$ derivative of the field therefore has trace
$$
 q_b=(\partial_x Z_b)|_f
   =\kappa\,b\,r^{-5/3}
       +\kappa_1(\ell)b\,r^{-2/3}
       +\kappa\,c_b\,r^{-1/3} + e_b ,
 \qquad e_b\in L^2(r^{-1}dr\,d\ell),                                \tag{F4}
$$
where $\kappa=-\cos\alpha\,\phi'(\alpha)\ne0$ and $\kappa_1=-\cos\alpha\,\partial_\theta P_1(\ell,\alpha)$ are real. The exact derivative is $-\sin\theta\,\partial_r-(\cos\theta/r)\partial_\theta$. The radial terms vanish on this face. The remainder estimate follows by the angular endpoint bound used in (E4).

## 3. Finite integer order on almost every generator

We include a local nonflatness proof. At a point of the extended smooth Dirichlet wall a nontrivial own solution cannot vanish to infinite order from the fluid side. Lift it to a harmonic function by multiplication by $e^{kt}$ in an extra real coordinate. Use smooth boundary-normal coordinates, chosen orthonormal at the point, and odd reflection through the wall. The divergence-form coefficient of the lifted equation has zero normal–tangential cross block at the wall. Reflect the coefficient by the normal reflection on both indices. The extension $w$ solves the weak equation with a real symmetric Lipschitz positive definite coefficient $B$, $B(0)=I$, as follows by testing with the difference of a test and its reflected value on the original side.

In dimension $n=4$ set
$$
 \mu=\frac{X\cdot B X}{|X|^2},\qquad Z=\frac{B X}{\mu},\qquad
 H(r)=\int_{\partial B_r}\mu |w|^2,\qquad
 D(r)=\int_{B_r} B\nabla w\cdot\nabla\bar w ,
$$
where $B_r$ denotes a ball. We have $\mu=1+O(r)$, $|\nabla\mu|\le C$, $Z=X+O(r^2)$, $\nabla Z=I+O(r)$ and $Z\cdot\nu=r$ on the sphere. Green's identity gives $D=\Re\int_{\partial B_r}\bar w\,\nu\cdot B\nabla w$. Zero $H$ would force $D=0$ and vanishing on an open set, impossible for the original own solution. Differentiating the surface integral yields
$$
 H'=\frac{n-1}{r}H+2D+O(H).
$$
Indeed $\mu\partial_r w-\nu\cdot B\nabla w$ is a tangential derivative with coefficient $O(r)$ of bounded surface divergence. Integrate it against $\bar w$ in real part by parts on the sphere. For $D'$ take the divergence of
$$
    Z (B\nabla w\cdot\nabla\bar w)
         -2\Re[(Z\cdot\nabla\bar w) B\nabla w].
$$
Second derivatives cancel by symmetry and the equation. Its divergence is $(n-2) B\nabla w\cdot\nabla\bar w+O(r)|\nabla w|^2$. Since $Z\cdot\nabla w=r\,\nu\cdot B\nabla w/\mu$ on the sphere, integration gives
$$
 D'=\frac{n-2}{r}D+
             2\int_{\partial B_r}|\nu\cdot B\nabla w|^2/\mu+O(D).
$$
These identities hold for almost every radius, for example by local $H^2$ from difference quotients with the Lipschitz coefficient and radial integration. The functions of radius are locally absolutely continuous on the punctured interval. Cauchy–Schwarz yields $(rD/H)'\ge-CrD/H$. Hence the frequency is bounded above at small radii. Integrating the identity for $H'$ gives a lower power bound on $H$, excluding infinite order.

If the full tangential jet of $\zeta=U_x|_f$ vanished at a rim point, the zero Dirichlet trace and that jet, with the nonvanishing $x$ component of the graph normal, would give zero full Cauchy jets. Solving the equation recursively for the normal second derivative would give infinite order of $U$, already ruled out. The zero trace and smooth extension through the rim here refer to the real own wall.

Write $\zeta$ on the interior graph in $(\ell,r)$ with $\theta=\alpha$. For almost every $\ell$ some pure $r$ derivative at zero is nonzero. Otherwise, at a density point of the set where all such derivatives vanish, each smooth function $\ell\mapsto\partial_r^j\zeta(\ell,0)$ would have all derivatives zero, since a finite first nonzero Taylor coefficient makes a zero isolated. This would give a vanishing full tangential jet. For these almost-everywhere generators write
$$
          \zeta(\ell,r)=r^{m(\ell)}
                     [\zeta_0(\ell)+\zeta_1(\ell)r+O_\ell(r^2)],
                    \qquad \zeta_0(\ell)\ne0,                       \tag{F5}
$$
with a finite nonnegative integer $m(\ell)$. This does not use a single uniform simple-zero assumption around the rim.

## 4. No missing real component on an entire collar

If $\Re(\zeta q_b)=0$ on any complete open inner collar, then $b=0$. Indeed for almost every $\ell$ use (F5) and the trace estimate of (F4). After division by $r^{m-5/3}$ the expansion of the product is
$$
  \kappa\zeta_0 b+
       r(\kappa\zeta_1 b+\kappa_1\zeta_0 b)
        +r^{4/3}\kappa\zeta_0 c_b+o_\ell(r^{4/3})
$$
along a sequence $r\downarrow0$ on which $e_b$ stays bounded. Such a sequence exists by its $L^2(dr/r)$ bound. All three real parts must vanish. In particular both $\zeta_0 b$ and $\zeta_0 c_b$ are purely imaginary. This forces $\Im(\bar b c_b)=0$ almost everywhere, contrary to (F3) unless $b=0$. The same conclusion holds after any constant phase rotation by linearity in $b$.

Now take any real linear functional on $\mathbb C^N$ annihilating the shape image in (E12). It has the form $\Re\sum \gamma_j z_j$ with complex $\gamma_j$. Testing against all real velocities compactly supported in the inner collar gives $\Re(\zeta q_b)=0$ there for $b=\sum\gamma_j b_j$, since the positive graph factor $A$ is fixed. Thus all coefficients vanish. This proves real surjectivity. For even data use even densities, so testing by even velocities against the even product gives the same conclusion. The argument requires the whole collar, not a possibly disjoint single patch of an arbitrary smooth graph.

## 5. Every transposed pole vector supplies such a test

Let $\psi$ be in the bilinear transpose at $k$. It solves Helmholtz with the outgoing odd end, $\psi=0$ on the exterior plane and $\psi_x=0$ on the graph away from the rim by (P2). Thus $W=\psi_x$ is outgoing even, locally $L^2$ at the rim, is zero on the graph and has zero Neumann trace on the exterior plane off the rim. We prove
$$
           W=Z_b\quad\text{for a unique smooth }b(\ell).            \tag{F6}
$$

First $\partial_\ell^j\psi$ is locally $H^1$ up to the edge for every fixed $j$. In the coordinates of (E2), the weak form has smooth coefficients, and the graph term is a smooth tangential drift on the trace, now on the top with exterior-plane zero continuation. In terms of $(\ell,S)$ on the full graph-plus-plane the two faces together are one Lipschitz graph. The trace extended by zero on $S>0$ belongs locally to $H^{1/2}$. Drift coefficients extend smoothly through $S=0$ because the coefficient needed on $S<0$ comes solely from $f$, and the traces vanish on $S>0$. Therefore the full-plane approximation, real-part trace bound and localized difference quotient estimates of oblique-poles.md §2 apply to differences in $\ell$, which preserve the two trace regions. In particular localization by a cutoff in the flat sector costs a boundary term bounded by the integral of $C|\chi||\nabla\chi|\,|v|^2$ over the graph for the quotient $v$. Integrating vertically as in that proof bounds it by $C\|v\|_2\|\chi\nabla v\|_2+C\|v\|_2^2$, which can be absorbed with small gradient cost. Derivatives of smooth coefficients in the drift are handled by full-plane trace duality. Iteration gives the claim. Thus $\partial_\ell^j W$ is locally $L^2$ up to the edge for all $j$.

On dyadic annuli the local volume and face estimates of (E3) now give
$$
              r\,\nabla\partial_\ell^j W\in L^2,\qquad
              r^2\,\nabla^2\partial_\ell^j W\in L^2 .               \tag{F7}
$$
For clarity, first use the cutoff energy test on a doubled annulus to control $\rho\|\nabla W\|$ by the larger mass. Then multiply the local second-order estimate in (E3) by $\rho$. For tangential derivatives, commutator loads in the differentiated strong equation involve bounded coefficients times second and first derivatives of previous tangential orders, controlled after multiplication by $\rho^2$. In the local gradient test the source term is then bounded by this weighted load norm times the mass after multiplying by $\rho^2$. Both face conditions are preserved by $\partial_\ell$, since the exterior plane has unchanged $x$ derivative and the other face is fixed in these coordinates. Induction and bounded overlap prove (F7).

Cut off $W$ radially as in (E2) and write $\mathcal F$ for its flat transverse Laplacian off the edge. Then $r\mathcal F$ is in physical $L^2$ with all $\ell$ derivatives by (F7), the $O(r)$ second-order errors, and the known tangential derivatives of $W$. Solve on the full strip
$$
            (\partial_t^2+\partial_\theta^2)v=e^{2t}\mathcal F,
                       \qquad t=\log r .
$$
The right side is in unweighted $L^2(dt\,d\theta\,d\ell)$. The denominators $-\xi^2-\lambda_n^2$ give a strip $H^2$ solution with all tangential derivatives. The difference from the cutoff field has in each mode only the two homogeneous powers. Near $+\infty$ the growing power is excluded by strip mass, and near $-\infty$ the **physical** mass allows a negative power only for $\lambda_n<1$. This leaves precisely $b(\ell)r^{-\lambda}\phi$. On fixed strips the estimates yield smooth $b$ by the tangential bounds. The strip remainder belongs to physical $H^1$ at the edge by the Jacobian and the first-order derivative factors. Hence $W-Z_b$ has finite local energy up to the rim and is outgoing mixed homogeneous. Removing the rim for the weak equation by the cutoff argument of (E1), uniqueness gives (F6). The map $\psi\mapsto b$ is linear and injective, since $\psi_x=0$ throughout the domain forces $\psi=0$ by the exterior-plane zero Cauchy data.

For a transposed basis $\psi_j$ with the associated complex independent $b_j$, (P4) and (F6) give the shape derivative column at $V$,
$$
                 H(h)V=\left(\int h A\zeta q_{b_j}\,du\right)_j .   \tag{F8}
$$
The proof of §4 works for these complex independent densities as well, so this column fills $\mathbb C^m$ over real velocities, where $m$ is the full kernel dimension. No statement of surjectivity for the entire $m$-by-$m$ matrix is needed.

## 6. Splitting a real pole, including nonsemisimple poles

Use the analytic finite-dimensional reduction from oblique-poles.md §3 at the real pole. Its domain and test coordinates at the base point are fixed primal and transposed bases. The reduced matrix $M(z,t)$ uses frequency $k+z$ and shape $f+t h$. Thus $M(0,0)=0$, $\det M(z,0)$ has an isolated zero at zero and $\partial_t M(0,0)=H(h)$ is the shape matrix from (P4). There are no complementary-block contributions to this derivative because both off-diagonal couplings vanish at the base point.

### Invertible frequency derivative

If $C=\partial_z M(0,0)$ is invertible, use (F8) to choose a real $h$ with
$$
                        H(h)V=-i C V
$$
in coordinates. Hence $i$ is a root of $\det(w C+H(h))$. For $t>0$ the scaled matrices $t^{-1}M(tw,t)$ converge uniformly on compact sets to $w C+H(h)$. Its determinant is not identically zero because $C$ is invertible. Root counting on a small circle enclosing $i$ within the upper half-plane yields (F1). This covers any geometric multiplicity with an invertible frequency derivative.

### Singular frequency derivative

In this case use local analytic invertible left and right multipliers depending only on $z$ so that at $t=0$ the new matrix is
$$
          \operatorname{diag}(z^{s_1},\ldots,z^{s_m}),\qquad
                 1\le s_1\le\cdots\le s_m=s .
$$
To see this, put an entry of minimal vanishing order first by permutations, divide by its analytic unit, then subtract analytic multiples of its row and column to clear its column and row. The minimal order divides every entry as a power of $z$. Repeat on the smaller matrix, which has determinant not identically zero. The singular derivative implies $s\ge2$. These multipliers at zero simply change to independent primal and transposed bases in the shape pairing.

Write $r_0$ for the number of exponents equal to $s$. The bottom-right $r_0$ square block $H_*$ of the transformed shape derivative can be made invertible with a real velocity. The evaluation argument following (P5) applies on any open patch to the corresponding independent subfamilies, without the smooth physical column or (F8). For even velocities and even kernels use a patch and its reflected mate.

Set $z=t^{1/s}w$ for $t>0$, and divide row $j$ by $t^{s_j/s}$. On compact $w$ sets the transformed scaled matrix tends to a lower block triangular matrix. Its determinant tends to
$$
       \left(\prod_{s_j<s} w^{s_j}\right)\det(w^s I_{r_0}+H_*).
$$
Indeed the linear term in $t$ survives only on rows with $s_j=s$, and the error $O(t|z|+t^2)$ tends to zero after division. Take any nonzero eigenvalue of $H_*$. Among the $s$ roots of its negative there is one in the open upper half-plane, except possibly when $s=2$ and the roots are both real. In that case reverse the sign of the real velocity, giving a purely imaginary pair. Root counting on an upper-half-plane disk now gives (F1). This part of the proof does not use the presence of a physical incident plane at the original pole.

## 7. Interpretation

The imaginary flux (F3) controls a missing phase in the true shape response. At a genuine match the exceptional equation cannot be protected against general real perturbations by a phase collapse of the physical column. However the pole movement takes place on **changed** graphs and complex frequencies. It would give a nonperturbative obstruction at the original real graph if there were an independent theorem excluding upper-half-plane poles for these nearby graphs. No such exclusion is part of this proof. The graph drift is not self-adjoint and its imaginary contribution has no automatic passivity sign.
