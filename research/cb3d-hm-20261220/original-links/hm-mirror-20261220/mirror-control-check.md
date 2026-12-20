# HM95. Author check of the real controls and the infinite angular iteration

This file checks the main argument of [guide-primal.md](../hm-20261220/guide-primal.md), [guide-control.md](../hm-20261220/guide-control.md) and [guide-iteration.md](../hm-20261220/guide-iteration.md). I take the separate radial rank and seed assertions of hm95-radial.md and (H6)–(H7) of rooms-oblique-high.md with their stated complex pullback bounds as inputs. I checked their normalizations in this use. I found no blocking error in the principal argument. The conclusion is for (C15) at sufficiently large finite $|c|$. It leaves the full uniform-circle component and the obstruction to smoothness of the mixed field.

## 1. Coordinate, pressure and derivative

For $S+iX=t e^{-i\theta}$ the exact coordinates of (C2) satisfy
$$
 \varrho+i x=1+(S+iX)+(S+iX)^2/4,\qquad
 d^2=1+S+(S^2+X^2)/4 .
$$
Thus at the inner Dirichlet face $S=X=-t/\sqrt2$ one has
$$
 \varrho=1-t/\sqrt2,\quad
 d^2=1-t/\sqrt2+t^2/4,\quad
 (d\sqrt{\varrho})^{-1}=1+t/\sqrt2+O(t^2).
$$
In particular $\gamma_1=1/\sqrt2$ in (C4). The outward normal there points in the increasing $\theta$ direction. The conjugated normal coefficient on vanishing trace is $1/(d\sqrt{\varrho}\,t)$ at the reference. Retaining its actual analytic metric at a perturbed wall changes the relative factor by $O(t^6)$ even at the derivative counts below, by the zero jets. The (H7) parameter $t$ agrees **exactly**, and the transverse radius in hm95-radial.md equals this $t$ divided by $\sqrt2$. Hence phase independence in (C5) is preserved. For the radial starting geometry the whole term $Q E$ in the inner formula of guide-smooth.md must be set to zero, including any angular average. This is the exactly parabolic choice prescribed in the seed argument.

In strip coordinates the multiplication by $t^2$ before passing the Laplacian to the left leaves no first-order conformal term, since removal of the cylindrical derivative precedes the change. The first shifted solution has $Y=A t^\lambda\phi_0+t^{3/2}Y_1$ with $Y_1$ in strip $H^2$. Inserting it gives the displayed particular solution at $8/3$ in (C3). The smooth coefficient difference on $t^\lambda$ gives $t^{\lambda+3}=t^{11/3}$, strictly beyond $7/2$. The remainder term in the forcing is $t^{7/2}$ times an $L^2$ function, sufficient for the exact weight $7/2$ because $7/2$ is off the angular spectrum. There is neither a free nor a resonant power at $8/3$. The upper contour crosses $2$ and $10/3$, as required. Hence the annular norm of the pressure contributed by the remainder costs $r^{7/2-1}=r^{5/2}$ in $L^2(dt/t)$ by the strip trace. The omitted quadratic metric correction on the $C$ term and first correction on $D$ cost at most that order.

The stronger azimuthal counts used later do fit. From 26 energy-scaled strip $H^2$ derivatives the first forcing has at least 22 with the flat errors, and the first shift retains those. The two derivatives in $P_A$ and in the reinsertion then leave 20. Even losing another two in the cutoff equation leaves 18, sufficient for the 16 used in the off-diagonal $L^2$ estimate. On a shifted graph with small complex parameters these bounds use only finite graph derivatives and real-part ellipticity of the pullback. One can justify holomorphy in the stronger Hilbert norms by energy holomorphy and uniform bounds there. For example, projection onto a Fourier angular mode and comparison on a fixed strip extract the coefficients by bounded operations on the forcing and solution. For an annular derivative bound pass the energy Cauchy coefficients to the stronger norms by bounded weak compactness. The Cauchy series on smaller parameter disks then converges in the stronger norm. This argument uses the actual translated data in a fixed small neighborhood and costs no order-dependent radius in the output Fourier block.

For a height variation $h$ compactly supported inside the graph, the Eulerian derivative on the graph equals $-h q/J_f$, and the graph measure is $J_f du$. In the bilinear Green identity for $U'\partial_\nu Z-Z\partial_\nu U'$ the inward tube gives $2\lambda\int A' b\,d\ell$ while the graph gives $-\int h q Q_b\,du$. The outgoing terms on the hemisphere cancel. Since the rim radius is one, division by $2\lambda$ and by $2\pi$ gives exactly (C6). This uses no adjoint conjugation of $Q_b$ in the physical outgoing formula. Perturbations of individual columns are supported away from the rim even if their distances to it have no common positive lower bound. At the limit one uses continuity of the nonlinear equation.

## 2. Displaced output order

Write $s=Mt,\ M=|m|$ and $j=|n|-M$ when $|n-m|\le M/2$. Both indices then have the same sign and $|j|=|n-m|$. With the output carrier removed, (H7) gives
$$
 Q_{-n}e^{in\ell}
 =M^{5/3}\left[g_0(s)+M^{-1}(G_1(s)+j D_1(s))
                      +O_{C^6_\ell}\big(M^{-2}(1+j^2)\big)\right].
$$
To check the sign, expansion of $(1+j/M)^{5/3}g_0((1+j/M)s)$ has linear coefficient $(5/3)g_0+s g_0'=D_1$. No change of sign of the coefficient is needed for negative indices when using the absolute orders. The order correction of $g_1$ costs $O(|j|/M^2)$ and is in the remainder. All these estimates are on $1<s<2$.

The wall measure in (C6) including its constant is
$$
 \frac{1-s/(\sqrt2 M)}{2\sqrt2\lambda M}\,ds\frac{d\ell}{2\pi}.
$$
Thus the first metric correction on $C$ cancels the measure correction and the first correction of the reciprocal pressure remains in $G_1$. For the second control column in (C8) the powers from $h,Q,q_C,dt$ are $5/3,5/3,-1,-1$, respectively. They produce
$$
 d_1 C(\ell)
 \left[M^{4/3}L(b)+M^{1/3}(L_1(b)+L(b_1)+j L'(b))\right].
$$
All three requirements on these terms are necessary in this computation. The stated profile choices annihilate them identically in $j$ and $\ell$. Since $D_1/g_0=\lambda+s K'_\lambda/K_\lambda$, a dependence of $s g_0,s D_1,s^{7/3}g_0$ would give either a dependence of $1,s^{4/3}$ or a solution $Y=c+d s^{4/3}$ of $sY'=s^2+\lambda^2-Y^2$. The latter has an uncancelled $s^2$ term. This gives real compact profiles by ordinary finite-dimensional linear algebra on the test space.

For the $D$ term the power of $q_D$ is $-7/3$ in place of $-1$, giving order one with coefficient $D(\ell)$. The leftover terms of this column cost at most the sum of
$$
  C M^{-2/3}(1+j^2),\qquad C M^{-1}(1+|j|),\qquad C M^{-1/6}.
$$
For the last exponent use the annular norm bound of (C4) in the variable $s$ with measure $ds/s$, giving $5/3+5/3-1-5/2=-1/6$. For the first column $h$ has power $1/3$, leaving $C(\ell)$ and errors at most $C M^{-1}(1+j^2)$. These calculations hold after up to six angular derivatives by the product estimates, with (H7) used after carrier removal. Thus (C13) gives entry errors bounded by $C M^{-1/6}(1+|n-m|)^{-4}$. Both row and column sums tend to zero uniformly with the high-column cutoff.

The carrier-removed $L^2$ bound (C11) allows a larger degree than needed. With the cutoff reciprocal singularity removed, the energy load costs $O((1+|n|)^2)$ by angular Poincaré and the weighted singular residual. On $t\asymp M^{-1}$ the unweighted residual costs at most $C M(1+|n|)^2$. The local energy-to-normal estimate of the correction on this annulus costs at most $C(1+M)^2(1+|n|)^2$. Fixed angular derivatives after carrier removal can be taken by differentiating the simultaneous rotation of the graph with fixed character, as in (H19). This requires only finite coefficient derivatives and the mixed inverse, with uniform bounds in a smaller complex ball. On the fixed low supports the same estimates have constants depending on those supports. The reciprocal singularity restricted to the annulus fits within (C11).

Consequently the regular matrix away from this diagonal has (C12) by 16 integrations by parts and Cauchy–Schwarz in wall variables. In particular the total cost before integrations is bounded by a degree seven polynomial since $5+5/3<7$. Away from the diagonal on high columns, $|n|+M\le5|n-m|$ and $|n-m|$ tends uniformly to infinity with the cutoff. Absolute row and column sums of these tails and of the omitted multiplication coefficients therefore tend to zero. The $A$ part has annular wall $L^2$ norm bounded by $C a_0$, since $t^{-1/3}$ is square integrable in $dt$. Its block norm is at most $C(1+N)^8 a_0$, within the allowed power 12.

All constants on high columns are chosen before fixing the finite low controls. The low columns of the regular derivative at the radial seed agree with the identity because the $A$ part vanishes there. Their continuity in full $\ell^2$ follows from fixed-entry continuity and (C12) on the finite set of columns. The arbitrarily large constants from the finitely many chosen radial profiles are harmless after a further shrink of the graph and incident-data ball. This verifies the order of the choices in (C10).

## 3. Complexification and exact finite inverses

Let $P_r,P_i$ be the two real incident coordinates, continued independently, and let the perturbation of the height be $h$. Write
$$
 A^\sharp(h,P_r,P_i)
       =\overline{A(\bar h,\overline{P_r},\overline{P_i})},
 \qquad
 \begin{pmatrix}y_1\\ y_2\end{pmatrix}
     =
 \begin{pmatrix}
    C_*&D_*\\
    \bar C_*&\bar D_*
 \end{pmatrix}^{-1}
 \begin{pmatrix}A\\ A^\sharp\end{pmatrix}.
$$
All bars on functions conjugate their values at real physical coordinates. In Fourier coefficients the second numerator entry is $\overline{A_{-n}(\bar h,\overline{P_r},\overline{P_i})}$. Hence its derivative uses the conjugate of $Q_n$ at the conjugated parameters, with the same carrier as the first derivative. The singular local model profiles and metric corrections are real. The two high columns after multiplication by this fixed inverse are the two real component columns of $C,D$, holomorphically extended. The inverse exists by (C5). The same fixed matrix relates the two leading scalar functions to the residual pair on each translated strip.

On the finite block let $L_N=P_N D_f\mathfrak A\,\mathscr R P_N$ and write $z$ for the collection of data. Rotation covariance for real angle $\theta$ gives diagonal conjugation of $L_N(z)$ by the character factors $e^{im\theta}$. Since the rotated data family stays in the holomorphic ball, analytic continuation gives exactly
$$
 L_N(S_\tau z)=\operatorname{diag}(e^{-m\tau})\,
                L_N(z)\,\operatorname{diag}(e^{m\tau}).
$$
This is a finite matrix identity on both components. Thus if (C10) is at most $1/2$ throughout this translated strip, one can invert the translated matrices with norm at most two in unweighted $\ell^2$. The same identity for the inverses gives the required shifted bound. Finite coefficient sums and $\|e^{im\ell}h_{j,M}\|_{C^p}\le C_p(1+M)^{p+2}$ yield (C14) with power $p+4$. At the real data the component map preserves reality and commutes with the transverse reflection when the graph and incidence are even. The synthesized update is real and even, also for a complex incident coefficient $\epsilon$.

## 4. Strip losses and convergence

Take the widths and orders of guide-iteration.md. The sum of $2(j+10)^{-2}$ is less than $1$, so the widths remain positive. At the intermediate width $\widehat\sigma_j=\sigma_j-\ell_j$ the scaled residual bound gives
$$
 (1+N_j)^{12}a_0\le C (1+N_j)^{12}\ell_j^{-3} e^{-N_j\ell_j}.
$$
This extra strip loss before applying the inverse pays for the $C^2$ norms of both leading coefficients. Explicitly $(1+N_j)\asymp N_0(3/2)^j$ and
$$
 \frac{N_j\ell_j}{\log(2+N_j)}
       \ \ge\ c\frac{N_0}{\log(2+N_0)}
                \frac{(3/2)^j}{(j+10)^3}.
$$
The last factor has a positive infimum. All fixed powers of $N_j$ and $\ell_j^{-1}$ are therefore absorbed uniformly in the induction by taking $N_0$ large. With the real Newton update calculated on the full block, rotation covariance cancels the first-order terms on that block at every intermediate shift as well. The remaining first-order tail at width $\widehat\sigma_j-\ell_j$ has norm at most
$$
             C(1+N_j)^{104}e^{-N_j\ell_j} r_j.
$$
This follows from the Fourier estimate on the strip for the residual plus the full derivative applied to the update. The quadratic remainder on the same strip costs at most $C(1+N_j)^{208}r_j^2$ by uniform holomorphy on a larger data ball. Thus (C18) holds. The ratio $N_{j+1}\ell_{j+1}/(N_j\ell_j)$ is at most $1.6$ for large $N_0$, including the ceiling. This leaves the fixed margin $0.4N_j\ell_j$ for the powers and constants in (C18).

The update bounds at order 100 are summable and their sum tends to zero as $N_0$ increases, since $N_j\ell_j\ge c N_0(5/4)^j$ for some $c>0$. Thus the translated solution segments stay in the reserved ball. Each fixed-order norm has the same type of summable majorant. Only the order 100 bound must be small to run the iteration. At fixed $N_0$, each finite update tends to zero with $\epsilon$ by finite-dimensional inversion and continuity, and the summable bound gives convergence to the seed in every fixed norm. Each finite update vanishes near the rim, so the limit has zero change of every rim jet. The nonlinear residual vanishes by its continuity in the finite norm and (C17). The graph is a single limiting smooth graph for each fixed small $\epsilon$.

## 5. Physical scope and symmetry check

At the radial seed one has a full one-dimensional oblique kernel by the stated step and complementary-block inputs. A small smooth change of graph preserves invertibility of the complementary block by pullback of the volume form and of the divergence drift in the boundary duality. The controlled mixed solution supplies a nonzero kernel element because its $x$ derivative is outgoing with energy regularity by (C3), and the homogeneous equation follows from (O1) and the logarithmic edge cutoff. An identically zero derivative would force the scattered field to vanish along the negative half-rays by decay, contradicting the nonzero incident trace. Its outgoing primitive equals the scattered field by the same ray argument. Consequently the primitive space remains a complex line and contains (C15) after scaling by $\epsilon^{-1}$. The line cannot contain the specified atom alone since its angular average differs by a nonzero multiple of $J_0$ while the nonradial components already fix the scale. The claimed uniform exclusion under changing the rest of the housing refers to completions preserving the true lower restriction of oblique.md §1.

The coefficient $D$ remains uniformly nonzero in the unscaled solution for sufficiently small perturbation by continuity and (C5). At $A=0$, the trace along the visible ray has a $t^{10/3}$ term with nonzero coefficient and remainder $O(t^{7/2})$ after subtraction of the smooth $C$ term in the conjugated variable. Multiplication by a smooth nonvanishing weight and a smooth local coordinate change do not remove the fractional term. Hence no $C^4$ mixed extension along that ray is possible, including after the rescaling by $\epsilon^{-1}$.

For $h_{\rm pass}=L(\varrho^2)e^z$ the azimuthal translates of $e^z$ are entire compositions with linear coordinates, bounded with every fixed Cartesian derivative on the unit disk for the bounded shifts used here. The radial flat factor is unchanged by rotations. At any radius away from the two rims and the center, the synthesis controls have only finitely many angular orders in a neighborhood of that radius since $1<Mt<2$ on their high-order supports. Smooth convergence therefore permits grouping all iterates at that radius by those finitely many orders. Separating the exponentials in the rigid tangency test at each radius gives the two $e^{2z}$ and $e^z$ constraints in guide-iteration.md. In particular $L'/L=2/(w-a^2)^3+2/(w-1)^3$ is strictly decreasing on each interval of regularity. This kills the possible remaining constant translation and rotation coefficients. The chosen nonrotational addition is compatible with the complex shifts and with the exact cancellation of $A$.
