# Two large signs in a hidden reservoir, without control of the throat

HM author theorem. This is the singular housing of throat.md, now with **no limit geometry at any scale**. The tests use the true unbounded exterior and the actual positive chamber. Compressing the pressure onto finitely many radiation modes would not justify the sign argument. We first force **every fixed inverse power** of exterior amplification at the small sphere. Taking the spherical mean then forces amplification for both signs of the same real projection. An order-three estimate in the aperture radius is needed to transfer this to the real chamber.

## 1. Geometry and results

Take the first two items of throat.md §1 at $k=1$, replacing $L\epsilon$ there by $\epsilon$. In particular all negative material and the window lie in $B_\epsilon$ about a point of the mirror plane (the origin), and the rest of this plane outside the ball is in $E$. We use
$$
 \mathcal D=(G_A\cap\{x<0\})\cup I\cup C
$$
as in that file, with genuine Dirichlet faces, Neumann on visible mirror at a match, and no condition imposed on the transmission across $I$. If an inner edge of the plane needs specification it must meet the boundary description in that item. The positive chamber $C$ may overhang, have thin internal passages, arbitrary height, topology and volume, and even multiple components joined through the negative part. The real physical exterior problem and mirror symmetry of the data are the only source of the field used on this domain. No $J$ is needed.

**Theorem.** There are absolute $C_0,\epsilon_0>0$ such that at a match of distinct materials with $\epsilon<\epsilon_0$,
$$
             \lambda_2(C)\le 1+C_0\epsilon^3 ,
             \qquad
             |C|\ge 2\,|B_\pi|(1+C_0\epsilon^3)^{-3/2}.
 \tag{N1}
$$
Here the spectrum uses the full Dirichlet form on the chamber, **including its aperture**. If $J$ symmetry is imposed one can take the second eigenvalue in the even space. In fact two nonnegative functions in $H^1_0(C)$ with disjoint positivity sets have the stated Rayleigh upper bound. These are truncations of the two opposite signs of one real component of the **same** physical field. The volume bound uses the Faber–Krahn inequality on their positivity sets.

In particular a family below two ground-state volumes by any fixed margin cannot match for sufficiently small openings, regardless of the tuning of any one eigenvalue. Nor can one use a chamber of arbitrarily large volume with a gap above its first Dirichlet level of the specified kind ($\lambda_2>1+C_0\epsilon^3$). This is different from merely requiring one very close eigenvalue of an omitted region. The theorem is compatible with the earlier regular-neck test, which has no second-level threshold but requires compactness on several scales.

## 2. Excluding all finite orders of amplification

Use $\mathcal U=p+v$ for the even continuation of the actual negative field outside $B_\epsilon$ as in throat.md. It is the common exterior total in $E$ there. To see this even if $E\setminus\bar B_\epsilon$ is disconnected, at each negative point of $E$ it is the physical $U_A$ by definition, and at each positive point use equality of the mirror totals in $E$ and reflection. At the end $v$ is outgoing. Let
$$
 S=2\epsilon,\qquad
 M=1+\sup_{1/4\le r\le1,\ \omega\in S^2}|\mathcal U(r\omega)|.
$$
For each fixed $P>0$, along any putative matching sequence with $\epsilon\to0$ we have
$$
       \int_{S^2}|\mathcal U(S\omega)|\,d\omega
                         \ \gg\ M\epsilon^{-P}                 \tag{N2}
$$
with ratio tending to infinity.

Suppose instead that the left side were bounded by $C M\epsilon^{-P}$ on a subsequence. The outgoing expansion, (H5) of throat.md and the spherical harmonic addition theorem imply that the contribution of order $l$ to $r v$ on $r\ge\rho>0$ is bounded by
$$
          C_\rho (2l+1) M\epsilon^{-P} S(S/\rho)^l.
$$
Indeed the orthogonal projection kernel at order $l$ has sup norm at most $(2l+1)/(4\pi)$ and the incident term costs only a constant on the inner sphere. This bound includes the limit after multiplication by $e^{-ir}$, hence also bounds the FF4 coefficient function up to $4\pi$. Take a fixed integer $m>P+1$. The **whole** tail above $m$ is $o(M)$ on the specified range including the far limit. The low outgoing coefficients are bounded by $C_m\|F\|_2$ by their far limits. With $\rho=1/4$ we obtain
$$
 M\le C_m(1+\|F\|_2)+o(M),\qquad
 \|F\|_2^2=16\pi^2\Im F(e_3)\le C_m\|F\|_2+o(M).
$$
The second identity is the true optical formula (H2) at unit incidence. Thus $M$ is bounded. Passing to a subsequence gives convergence of all low coefficients, locally uniform convergence of $\mathcal U$ away from zero, and a uniform bound on $r v$ at every $r\ge1/4$. The limit $U_*$ is the prescribed plane plus a finite point multipole.

Here are details excluding this limit **without a geometric cone assumption**. Outside some fixed ball the common continuation has no zeros. Therefore the whole filled body $O$ is contained in that ball. Otherwise take a most distant point of its closure, approached by the exterior radial segment. The physical total is zero there, and the continuation is regular at that point, a contradiction. Also $|O|\ge |B_\pi|$ by the nonempty bounded Dirichlet piece of the actual total from separator.md §3 and Faber–Krahn. Equivalently one can use its local Sobolev volume bound with a smaller absolute constant. Consequently a positive measure of radial directions, bounded below uniformly, intersects $O$ at radii between two fixed positive bounds. This follows by deleting a small fixed central ball, then integrating in polar coordinates. At the outermost exit in every such direction we have a true zero of the continuation, by approaching the exit from $E$. The limsup of the direction sets has positive area (one can use open directions intersecting the interior). Compactness in the radial interval for each direction separately gives a real zero of $U_*$ there.

This contradicts the single-center proof of throat.md §5. In applying that proof replace the open direction set initially by a positive-measure set. The leading-coefficient, denominator and discriminant exceptions are proper algebraic sets in stereographic coordinates, of measure zero. Use a countable cover by the remaining branch neighborhoods and finitely many real root branches on each one. Some branch has a positive-measure zero set for the analytic full equation, hence an open zero set by real analyticity. The rest of the proof is unchanged (avoid the single forward direction). This proves (N2).

## 3. One phase, two signs

For each member choose $w=\Re U_A$ or $w=\Im U_A$ so the integral in (N2) for the corresponding real component of $\mathcal U$ is at least half the original. Denote its positive and negative parts on $\mathcal D$ by $w_+,w_-$. The mean of the **signed** component on the small sphere has absolute value at most $C M/S$, since the order-zero outgoing coefficient is controlled by the spherical mean at a fixed macroscopic radius. Thus the integral for **each** sign is larger than $M\epsilon^{-P}$ for every fixed $P$ and all sufficiently small members. Both hemisphere integrals are half of their respective full integrals by reflection.

Write $R=1/2$ and
$$
                  T=\sup_{\mathcal D\cap B_{2\epsilon}} w_\pm,\qquad
                  N=\|w_\pm\|_{L^2(C)}
$$
separately for the two signs, using the same choice of $w$. Thus $T/(M\epsilon^{-P})\to\infty$ for each sign and fixed $P$. We prove with absolute constants
$$
                          T\le C(M+\epsilon N).               \tag{N3}
$$
All comparisons below involve one nonnegative part $v_0=w_\pm$. It is a weak subsolution of $(-\Delta-1)v_0\le0$ by convex approximation. At real walls its zero extension is still a subsolution on the open half-space by the same test with the derivative of the convex approximation zero at zero. On the exterior plane use even reflection of the true total before taking the nonnegative part. The comparison principle inside the balls below follows either by the positive-part energy test or by division by the strictly positive radial solution $j_0(r)=\sin r/r$. For mixed domains the latter has homogeneous Neumann data at $x=0$, so the positive part of the quotient difference is a test in the divergence form with weight $j_0^2$. There is no need for a uniform Lipschitz radius.

In the negative half on $2\epsilon<r<R$, a supersolution is
$$
                C M j_0(r)+C T\,\epsilon\cos(r)/r .
$$
Choose the absolute constants to dominate the two spherical boundaries. Both terms solve Helmholtz away from zero and have zero normal derivative on the exterior plane.

In the positive half extend $v_0$ by zero outside $C$. On $r=R$ it is bounded by $C N x$. To verify this first bound it by $C N$ on a fixed open annulus about $R$ by the mean-value inequality for the subharmonic lift $e^t v_0(X)$ in four variables. In that annulus the zero extension through the plane is allowed because all contacts there are Dirichlet or lie away from $C$. Near the plane center a four-dimensional ball of small fixed radius on the plane, with final coordinate zero, remaining in this annulus. Compare the lift on its positive half with the harmonic extension of opposite constant values $\pm C N$ on the two hemispheres. This has zero trace on the equatorial disk and is bounded by $C' N x$ on a smaller ball by interior gradient estimates and oddness. For the comparison with discontinuous boundary data use the maximum argument: at the equator the nonnegative harmonic comparison in the upper half has lower limit at least zero, and $v_0$ tends to zero. The part bounded away from the plane only needs the first estimate. Hence a supersolution for $2\epsilon<r<R$ on the positive side is
$$
                 C N\sin x+C T\,\epsilon\cos(r)/r .
$$
There are no nonzero boundary values on any additional true faces.

At radius $L\epsilon<R$ for $L>2$ these estimates bound both parts by $C(M+L\epsilon N+T/L)$. Apply the comparison with a multiple of $j_0$ on the **whole** $\mathcal D\cap B_{L\epsilon}$, using the actual transmission. One can take a strictly larger constant on the outer sphere first to allow testing away from it, then take the infimum. This gives $T\le C'(M+L\epsilon N+T/L)$. Choose $L$ large and fixed to absorb the last term. This proves (N3). It also bounds $v_0$ by $C(M+\epsilon N)$ throughout $r\le4\epsilon$, using the two annular comparisons again. In particular $N$ dominates $M$ by more than every inverse power, for each sign.

## 4. A two-dimensional test space

Take a smooth radial cutoff $\chi$ zero up to radius $2\epsilon$, one from $4\epsilon$ onward, with derivative bounded by $C/\epsilon$. On $C$ put $v=\chi w_\pm$. This belongs to $H^1_0(C)$ including the window. Testing with $\chi^2 w_\pm$ on the sign set (with sign reversed in the equation for the negative part) gives
$$
 \int_C(|\nabla v|^2-|v|^2)=\int_C w_\pm^2|\nabla\chi|^2
                      \le C\epsilon^3 N^2,\qquad
 \int_C v^2\ge (1-C\epsilon^5)N^2.
$$
If necessary use approximation by positive level truncations to justify the tests. The two functions have disjoint supports in the sense of nonzero values a.e., also with zero mutual energy. They are nonzero, and when the body and aperture preserve $J$ they are both even. This proves (N1) by min-max and the two applications of Faber–Krahn. All constants can be chosen uniformly for small $\epsilon$ by the sequence argument of §2.

The signs are those of a real field, and need not themselves solve Helmholtz through their nodal sets. In particular this argument does not show that two Dirichlet eigenvalues tend to one. A higher resonant sign-changing mode is a genuine remaining possibility at this point.
