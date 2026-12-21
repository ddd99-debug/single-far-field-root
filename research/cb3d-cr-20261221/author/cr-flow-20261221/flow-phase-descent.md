# Paid descent from a visible component of the true Robin error

## HS1. Scope and statement

Use the one-room mirror geometry of (R1) with the fixed envelope $O$, incident $e^{iz}$, and two true pressure inputs $g=(g_1,g_2)$. In this proof take the fixed local impedance $C=i\,\mathrm{Id}$ throughout. This is a separate experiment with the same physical zero as the other Robin tests. No decreases of different objectives are added. Write
$$
       v=(v_1,v_2),\quad t=\gamma v,\quad
       \tau^2=\Phi=\|t\|_2^2=-\Im\sum_j\int_\Sigma g_j t_j,
       \qquad b=\partial_\nu v|_I=P+i\tau Q_0                  \tag{HS.1}
$$
at a positive-error state. $\nu$ points out of the room. The pairs $P,Q_0$ are real. All controls will be real smooth graph velocities on a fixed compact **interior** patch of the buried face, at positive distance from $\Sigma$. They need not preserve extra symmetries or a Dirichlet eigenvalue at nonzero losses.

Use the full reference graph chart of HR1 with its safe margins. Impose in addition a fixed sufficiently high finite $C^M$ bound. One can choose $M$ once, independent of the desired smooth motion norm. All arguments below need only finitely many derivatives for the estimated signs, then the chosen velocities are smoothed in the reference chart. In particular the $C^{M-1}$ closure is compact and the real local field estimates hold through the required finite orders there.

Here is the local geometric condition on that chart class. On a buried patch in a slightly larger compact coordinate neighborhood, the real pressure pair $P=p(\cos\theta,\sin\theta)$ has $p>0$ and a regular real phase $\theta$ with a rectangle of level arcs as in HW4 of [flow-phase-wave.md](flow-phase-wave.md). On all arcs of an open interval of the level values require (HW.9). It is sufficient to impose this at each **zero-loss limit** in the closure, allowing the rectangle to depend on the limit, with the patch neighborhood prescribed in advance. Equivalently for the applications below one can arrange a neighborhood on which the test has strict margins. For example it suffices that the relevant arcs have subarcs of length $L>\pi$ on which $|w|^2<1-\pi^2/L^2$ with strict margin, where $w$ is the mixed entry of the second fundamental form between the level tangent and the perpendicular tangent.

Choose any finite list of bounded real linear functionals $\ell_l$ on the pair of complex $L^2(\Sigma)$ spaces, and $\delta>0$. Call a state visible for this list if
$$
                       \max_l|\ell_l(t)|\ge\delta\tau .           \tag{HS.2}
$$
There exist $\tau_*>0$, $c>0$, $A<\infty$ and, for each fixed $r\ge0$, finite $C_r,A_r$ such that at every visible state with $0<\tau\le\tau_*$ and fixed safety margin one can make a smooth reference increment $\xi$, supported in the patch neighborhood, with
$$
 \begin{split}
         \|\xi\|_{C^r}&\le C_r\sqrt\tau\,(1+|\log\tau|)^{A_r},\\
          \Phi_{\rm new}
             &\le\big(1-c(1+|\log\tau|)^{-A}\big)\Phi .            \tag{HS.3}
 \end{split}
$$
This is an actual nonlinear update with the same $O,g,C$. It does not assume a lower bound on any projected shape derivative. Even where all the leading first-order tests and the rank test are nearly degenerate, we use the high-frequency **second** variation and pay for its dissipative term.

In particular from a sufficiently small positive starting state with fixed low-order margin, one can keep paying for the updates until (HS.2) fails or a true zero is reached as a finite state or a smooth limit. In the latter cases the physical conditions give a genuine mirror counterexample. In the former case the cost of reaching a state past this test is itself controlled as in HS7. The result gives no claim that small visible states persist. A trajectory losing visibility at higher and higher frequencies is a remaining case. The geometry test is local on the buried patch and the constants may depend on the full fixed chart and envelope.

## HS2. The two phases and a limiting rigidity

The variational inverse and the physical equivalence at zero follow from (R1), also for this $C$. The form on $H^1(Q)$ with zero trace on $I$ has the term $i\int_\Sigma\gamma v\gamma w$. Testing against the conjugate gives (HS.1), and bilinear testing gives symmetry of
$$
                              V_{ij}=\int_\Sigma g_i t_j.
$$
The inverse is uniform on the fixed chart closure by norm continuity after pullback and uniqueness. The pullback uses the Lipschitz extensions fixing $\Sigma$ in HR1 or the supported motions of HF7. Local $H^1$ and the finite smooth bounds used below follow by the inverse and the homogeneous Dirichlet estimates on the larger buried patch. In particular $P$ is uniformly bounded in the needed finite orders.

Set $Y=\Im v/\tau$. Its two components have zero trace on $I$, and
$$
                 \gamma Y=\Im t/\tau,\qquad
                  \partial_\nu Y|_\Sigma=-\Re t/\tau .             \tag{HS.4}
$$
Consequently $Y$ has bounded $H^1$ norm by the same Robin inverse, using the two displayed quantities to give the Robin input. Its pressure $Q_0$ is uniformly bounded through the needed finite orders on the patch. Given a visible sequence with $\tau\to0$, take a subsequence converging in $C^{M-1}$ of the graphs and in the required local orders of $v,Y$ after pullback. The $v$ converge to a zero-loss solution $u$ by continuity. It is real by (R1). The normalized traces $t/\tau$ have a weak $L^2$ limit still satisfying the finite-list visibility by subselection. The $H^1$ weak limit $Y_*$ satisfies (HS.4) in the limit, using the trace theorem and the weak Green identity. Thus $Y_*$ is nonzero. The notation $P_*,Q_*$ refers to the limiting pressures of $u,Y_*$ on the patch.

If $P_*\cdot Q_*=0$ on the rectangle, write $Q_*=a J P_*$ with the quarter turn $J$ of HW4. Then $a$ cannot be constant on any open subpatch. Indeed if $a=c$ there, both $Y_*$ and $cJu$ have the same Cauchy data on the subpatch. Zero extension of their difference across the subpatch and interior uniqueness give $Y_*=cJu$ throughout the connected room. Hence $\Re(t/\tau)$ has weak limit $-c Jg$. Symmetry of $\Re V$ would then require the matrix $\int_\Sigma g_i (cJg)_j$ to be symmetric. Its two off-diagonal entries differ by $c\int_\Sigma(g_1^2+g_2^2)$ up to sign. This forces $c=0$, since the actual plane pressure cannot be identically zero on an open face by Cauchy uniqueness and the plane at infinity. It contradicts $Y_*\ne0$.

This is where an arbitrary solution of the homogeneous equation on the buried patch would not suffice. The relation between the two real phases at the opposite face and the exact transpose symmetry enter the argument.

## HS3. The actual Hessian at the current geometry

Let $X$ denote a supported reference displacement vector on the wall, obtained by multiplying the original fixed reference normal by a scalar speed $\xi_0$. On the current buried face write $h=X\cdot\nu$, $X_T=X-h\nu$. Vary in a straight line in the reference chart. All quantities differentiated here are at the current geometry. The Eulerian derivative of $v$ has zero Robin datum on $\Sigma$ and Dirichlet value $-h b$ on $I$. This follows by pulling the variational equation back under the motion, differentiating the inverse, then subtracting the transport. The motion is supported off the interface. Ordinary local Dirichlet regularity justifies the boundary differentiations on its support. Write $w_f,\Lambda,L$ as in HW1, componentwise. The three identities needed are
$$
 \begin{split}
       t'&=-\gamma w_{hb},\\
       \Phi'&=-2\tau\int_I h\, P\cdot Q_0,\\
       \Phi''&=2\|\gamma w_{hP}\|_2^2
          -2\tau^2\|\gamma w_{hQ_0}\|_2^2
          +4\tau\int_I h Q_0\cdot L(hP)+\mathcal R,\\
       |\mathcal R|&\le C\tau\|P\cdot Q_0\|_{L^\infty(\operatorname{supp} h)}
                                             \|\xi_0\|_{C^1}^2 .
                                                                    \tag{HS.5}
 \end{split}
$$
Indeed Green's identity gives $(\sum_j V_{jj})'=\int_I h\,b\cdot b$, with the dot bilinear. The material derivative of $b$ is
$$
             -\Lambda(hb)-H h b+X_T\cdot\nabla_I b ,
$$
where $H=\operatorname{div}_I\nu$. Here $\partial_{\nu\nu}v=-H b$ by the equation at the zero wall. The derivative of the unit normal pairs to zero with the purely normal original gradient. The area derivative is $Hh+\operatorname{div}_I X_T$. Differentiating the scalar integral and integrating its tangential derivative by parts leaves $-2\int_I h b\cdot\Lambda(hb)$ plus the integral of $(h'-Hh^2-X_T\cdot\nabla_I h)b\cdot b$. The material derivative $h'$ uses the varying unit normal and is bounded by $C\|\xi_0\|_{C^1}^2$. Taking the negative imaginary part gives the claimed remainder. In the leading term use transpose symmetry and $\Im\int f\Lambda f=\|\gamma w_f\|_2^2$ for real $f$, which follows by Green's identity and the homogeneous Robin condition. This proves (HS.5).

On a slightly larger safe neighborhood the trace map is three times differentiable and its directional derivatives through order three along this segment have norm bounded by $C_j\|\xi_0\|_{C^1}^j$. Indeed the supported reference extension can be made with this first spatial derivative control. The pulled forms on a fixed space use smooth rational functions of the deformation gradient near identity and the inverse is uniform. Their boundary data are unchanged. This argument also supplies all Taylor remainders used in the actual update below.

## HS4. The subspace of negative cross terms

It suffices to prove (HS.3) along a subsequence of every visible sequence with $\tau\downarrow0$, with uniform powers independent of the sequence. Indeed if fixed powers obtained this way failed with any uniform constants, choose a sequence violating the bounds with increasing constants and shrinking thresholds. A convergent subsequence would contradict the claimed estimates. We make all controls by the fixed constructions below with constants allowed to depend on the limiting data. The powers and a fixed rule for the higher derivative bounds in the smoothing step can be chosen in advance.

Put $l=\lceil 1+|\log \tau|\rceil$, $N=l^{20}$. Pass to the limit subsequence of HS2 and take a fixed compact strip containing the needed level rectangle in the interior of the patch. On it the normal projection of the reference normal is bounded away from zero, since the graphs are in the safe tube. First suppose
$$
                      \sup_{\text{strip}}|P\cdot Q_0|\ge N^{-20}.  \tag{HS.6}
$$
A bump of unit height on a disk of radius $cN^{-20}$, extended inside the larger patch neighborhood, can use the favorable sign so that $-\Phi'\ge c'\tau N^{-60}$. This follows by the uniform first derivatives of $P,Q_0$ and the area and normal projection margins. Its $C^m$ norm in reference coordinates is at most $C_m N^{20m}$. The second derivative of the loss along this reference direction is at most $C N^{40}$ in absolute value by HS3. Taking a step of size $c''\tau N^{-100}$ gives a true decrease at least $c'''\tau^2 N^{-160}$ by Taylor's formula. The single-step cost obeys (HS.3).

In the remaining case $P_*\cdot Q_*=0$ on the strip. On a suitable smaller rectangle write
$$
    P=p(\cos\theta,\sin\theta),\qquad
    Q_0=a JP+\epsilon_0 P,\qquad
       a=\frac{JP\cdot Q_0}{p^2},\qquad
                     \|\epsilon_0\|_\infty\le C N^{-20}.           \tag{HS.7}
$$
Here all the geometric phase variables belong to the current state, with local phase lifts converging in the required finite norms. Use a rectangle with level arcs as in (HW.9) at the limit. The function $a_*$ of HS2 cannot be constant on any open subpatch. If the product of the directional derivatives of $\theta_*$ and $a_*$ is negative somewhere on the rectangle, apply (HW.8). Otherwise $a_*=A(\theta_*)$, $A'\ge0$, with $A'>0$ on a subinterval by nonconstancy. Apply (HW.10)–(HW.13). In both cases we obtain carriers
$$
               h_i^0=\chi\cos(N_i\phi)/p,\qquad
       N_i=N+i\lfloor \sqrt N\rfloor,\qquad 1\le i\le\lfloor N^{1/3}\rfloor
$$
for which the cross quadratic form of HW5 has upper bound $-c N^{-3}$ on real coefficient vectors of Euclidean norm one. The order $N^{-3}$ is needed even though the generic direction in (HW.8) uses only the order $N^{-1}$.

For each carrier divide by the current normal projection of the reference normal and pull back to the reference chart. Smooth this scalar in the fixed chart by a fixed compact mollifier at scale $N^{-64}$, using zero extension within the chart. The supports lie in a fixed compact subset of the open patch neighborhood. Before smoothing the fixed $C^j$ bounds for $j\le3$ are $C N^j$. The $C^2$ change per carrier is at most $C N^{-61}$. After smoothing one has the higher bounds $C_m N^{64m}$ using only the sup norm before smoothing. Take any real coefficient vector of norm one and let $\xi_0$ be the corresponding linear combination of these smoothed scalar speeds. Write $h$ for its actual room-normal component. By the sum bound $N^{1/6}$ on the absolute coefficients,
$$
       \|\xi_0\|_{C^2}+\|h\|_{C^2}\le C N^3,\qquad
                     \|\xi_0\|_{C^m}\le C_m N^{64m+1}.            \tag{HS.8}
$$
The physical $h$ differs from the corresponding original combination by $O(N^{-60})$ in $C^2$. By the local $\Lambda$ estimate of HW1 this changes its cross form by at most $C N^{-57}$. The extra term $\epsilon_0 P$ in (HS.7) contributes at most $C N^{-14}$ by moving $L$ onto $hP$ as written in (HS.5). No high derivative of the small longitudinal error is used. Consequently
$$
                    \int_I h Q_0\cdot L(hP)\le -c' N^{-3}.        \tag{HS.9}
$$
The geometric term in (HS.5) is bounded by $C\tau N^{-14}$, choosing the initial strip to contain all these supports with room. All estimates hold on the entire coefficient sphere. This freedom will remove the positive dissipative term.

## HS5. Removing the first-order transfer on the same room

Consider $w=w_{hP}$ for the true current pressure $P$. Its global $H^1$ norm is at most $C N^3$ by HS4, an ordinary Dirichlet trace lift on the support and the uniform inverse. The following choice of the real unit coefficient vector yields
$$
                           \|\gamma w\|_2\le \tau^2 .              \tag{HS.10}
$$
The construction is a finite linear system and does not assume an analytic buried wall.

Choose a fixed smooth ambient separating function $s$ equal to zero near the support neighborhood of the carriers and one near $\bar\Sigma$, using the compact charts with a positive gap. For the limiting configuration and sufficiently close configurations on the subsequence such a common function exists. In $1/8<s<7/8$ the field is homogeneous with zero Dirichlet value on every boundary portion present. The extension by zero beyond the room is $H^1$ there. For $m=\lceil10l\rceil$ consider nested bands
$$
             A_j=\{1/4+j/(8m)<s<3/4-j/(8m)\},
                         \qquad 0\le j\le m
$$
and the analogous half indices. We integrate in the room or use the zero extension there. Work in a fixed large box containing the rooms and the bands of interest, or take $s$ equal to one outside such a box. Caccioppoli with cutoff equal to one on $A_{j-1/2}$ and supported in $A_{j-1}$ gives
$$
              \|\nabla w\|_{L^2(A_{j-1/2})}
                        \le C m\,\|w\|_{L^2(A_{j-1})} .
$$
Indeed test with the cutoff squared times $w$ in the weak equation, using the zero trace on the buried boundary in this band.

Cover $A_j$ by cubes from a regular grid of side $\eta/m$, with fixed small $\eta>0$. Cubes meeting this band lie in $A_{j-1/2}$ by the fixed gradient bound on $s$. Impose that the average of the zero extension of $w$ on every such cube is zero, for both components and both real and imaginary parts. These requirements for every $1\le j\le m$ are at most $C_\eta m^4$ homogeneous real equations in the real coefficients, by linearity of the boundary value problem. There are $\lfloor N^{1/3}\rfloor$ unknowns, larger than this count for large $l$. Choose a unit real vector in the nullspace. Poincaré on the cubes and the preceding estimate give
$$
            \|w\|_{L^2(A_j)}\le C'\eta\|w\|_{L^2(A_{j-1})}.
$$
Choose $\eta$ so that $C'\eta\le1/2$. Thus on a fixed smaller central band the $H^1$ norm is at most $C2^{-m} N^3$ by one more cutoff estimate. Cut $w$ off to zero toward the carrier support, leaving it unchanged near $\Sigma$ and placing the transition in that smaller band. The resulting solution has zero Dirichlet data on $I$, homogeneous Robin data on $\Sigma$ and a volume forcing bounded by $C2^{-m}N^3$ in $L^2$ by the product rule. The uniform inverse proves (HS.10), since $2^{-m}N^3=o(\tau^2)$.

The vector is chosen after the actual pressure, graph and all the smoothed carriers are known. Thus no truncation of the physical pressure, approximation of the far field or fictitious control of separate quadratures has been made.

## HS6. A genuine negative step

By (HS.5), (HS.8)–(HS.10) the selected direction has
$$
             \Phi''\le-c\tau N^{-3},\qquad
                       \|t'\|_2\le C\tau N^3 .                    \tag{HS.11}
$$
For the latter estimate use $t'=-\gamma w_{hP}-i\tau\gamma w_{hQ_0}$ and the uniform energy bound for the second field from its own real patch input. Change the sign of the unit coefficient vector if needed so that $\Phi'\le0$. Let $z\ge0$ be the step parameter. On the segment the trace derivatives of order two and three have bounds $C N^6$ and $C N^9$ by HS3, using (HS.8). Thus
$$
 \left|\Phi(h_{\rm ref}+z\xi_0)-\Phi(h_{\rm ref})
             -z\Phi'-z^2\Phi''/2\right|
          \le C\left(\tau z^3 N^9+z^4 N^{12}\right)              \tag{HS.12}
$$
for $zN^3\le c'$ with chart margin. Here $h_{\rm ref}$ is the current reference height. To see the improved cubic error expand $t+zt'+z^2 t''/2$ with trace remainder at most $Cz^3 N^9$, use $\|t\|_2=\tau$ and the second inequality in (HS.11), and square the norm. All products of higher degree are absorbed by the displayed terms. A bound by a geometry-dependent third derivative of $\Phi$ alone would lose the small factor in the cubic term.

Take $z=\sqrt\tau\,N^{-20}$. The error in (HS.12) is then $o(\tau z^2 N^{-3})$. Hence the true recomputed loss drops by at least $c\tau^2 N^{-43}$, with scalar displacement cost at most $C_m\sqrt\tau N^{64m+1}$ in order $m$. Together with (HS.6) this proves (HS.3), for example with $A=3200$ and $A_r=20(64r+1)$ after adjusting constants.

For the uniformity assertion of HS4, all the mollifier and bump estimates of order $r$ after the finite tests use a single fixed atlas and derivative constants of order $r$ for fixed reference kernels. In the first case one can fix the small disk fraction using the uniform first derivative bounds. In the second case the limiting amplitude may be normalized to sup norm at most one and the quotient by $p$ and the normal projection is bounded on the chosen support. Thus the higher costs have bounds by a fixed sequence of constants depending on the atlas, kernels and $r$, times one sequence-independent power of $N$ at that order and a finite common factor for the chosen subsequence. A contradiction to uniform constants would select a sequence where the permitted common factor tends to infinity, the gain constant tends to zero and the threshold tends to zero. On its compact subsequence the constructions just given supply one fixed finite factor and a positive gain constant, a contradiction. The local expansions, their finitely many differentiated remainders, the twenty integrations by parts and the presmoothing $C^3$ bounds all require only fixed finite derivatives of the field and wall. One can take $M$ in HS1 larger than all these finite requirements after the local elliptic estimates, with extra orders for subsequence compactness. None of these choices grows with $r$.

## HS7. Iteration and the remaining escape

Use dyadic ranges $a/2<\tau\le a$ starting at $a=\tau_{\rm start}$. The number of steps starting in each range before visibility fails or the range has been left is at most $C(1+|\log a|)^A$, by the gain in (HS.3) or by summing decreases at least $c' a^2(1+|\log a|)^{-A}$. Thus the total cost of these steps in any fixed $C^r$ norm is bounded by
$$
                  C'_r\sqrt a(1+|\log a|)^{A+A_r}.                \tag{HS.13}
$$
This holds even for a step crossing several ranges. These bounds are summable. Use the finitely many low-order bounds through $M$ to choose a starting threshold with total costs below half the given safe margin and single-step bounds inside the remaining margin. Induction keeps the estimates valid without an assumption on all higher norms of future states. If a finite step gives a zero, (R1) applies. If the motion continues through all ranges, the same reference heights converge smoothly. They preserve the fixed complete-wall joins, the unchanged open arm, the connectedness conditions and a positive asymmetric room by the safe chart margins. The pulled forms converge and the limit loss is zero, so (R1) again gives a true physical match.

There is a useful contrapositive. In a chart without a smooth completion, from every sufficiently small visible state with the prescribed margin there is a paid trajectory to a state where **all** the given measurements of $t/\tau$ are smaller than $\delta$. If there is a sequence of arbitrarily small starting losses with that margin, let the finite lists increase to a countable dense list of unit Hilbert tests and $\delta$ decrease to zero, choosing the starting losses below the corresponding thresholds. The states at the ends have normalized traces converging weakly to zero. One can require the cumulative changes to tend to zero in every fixed smooth norm by the diagonal choice using (HS.13). This implication does not assert that any such starting sequence exists. The thresholds can deteriorate as the list grows or the visibility margin shrinks.

## HS8. The geometric test on the U reservoir

The long-arc hypothesis is compatible with the genuine resonant anchors in U. Here are details of a selection, using U3, U5, U10, U11 and DT2. The physical reservoir starts as the ball with first excited triplet at one, of radius $r_*$ equal to the first positive root of $\sin r-r\cos r=0$, so $r_*>\pi$. The two relevant directions on it have pressures proportional, up to a fixed nonsingular real change of pair coordinates, to $(n_x,n_z)$ in unit angular coordinates. Their phase levels off the $y$ poles are meridian arcs, and the gradient of their phase is nonzero. The latter remains true under a nonsingular real change, since the angular derivative of the argument of an invertible linear image of $(\cos t,\sin t)$ equals its determinant divided by the squared length. Choose a narrow longitude band away from the finitely many mouth directions and control patches, and away from the poles retain a meridian subarc of length strictly greater than $\pi$. Its entire band has $w=0$ on the initial sphere. The small remote spectral controls and disk flattenings of U3 may be chosen so that the conormal pair on this compact band remains close in any prescribed finite norms by energy convergence and ordinary local Dirichlet estimates on the unchanged smooth patch. The ports of U5 are kept off the band. Thus on the fixed reservoir the regular arc and strict inequality persist. All choices concern the buried wall.

To check the **actual** Robin phases on a late finite anchor, use the decomposition in (DT.5) with $L=-i\,\mathrm{Id}$ on $\Sigma$ and the two real right sides $g_j$. In the notation of DT the candidate $(z,c)=(0,e_j)$ has residual bounded by $C d_j$, since the normalized true conormals $N_j$ in that notation differ from $g_j$ by this amount. Here $e_j$ denotes the corresponding coordinate vector, with the error $d_j$ indexed by the anchor. The uniform inverse in DT2 therefore gives the actual scaled fields equal to the corresponding normalized Dirichlet basis up to a term tending to zero in energy. More explicitly the finite basis coefficients approach the two coordinate vectors and the unamplified orthogonal remainder is $O(d_j)$ in energy. On the chosen remote buried band the equation is homogeneous with zero Dirichlet trace. The geometry there is fixed or smoothly convergent by the construction, so local estimates give convergence of all fixed conormal orders after the same positive scaling. The limiting pair of real conormals is the one on the selected reservoir by the convergence of the isolated doublet. Consequently the geometric test holds for the real parts in (HS.1) at the actual finite anchors and in a sufficiently small graph neighborhood of each, by continuity. None of the uniform local step thresholds for one such neighborhood is claimed to hold uniformly across the collapsing passages of the sequence.

In particular HS8 does not certify that a given U loss lies below its own payment threshold, nor that (HS.2) will hold through all subsequent levels. The remaining high-frequency and initial-margin issues concern a single fixed experiment.
