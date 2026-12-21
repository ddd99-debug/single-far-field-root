# Physical flux, motion and the conditioning of simultaneous buried controls

## HF1. Statements

Use HR1 of [flow-resolution.md](flow-resolution.md). Thus we have one fixed envelope $O$, a fixed reference tube for buried velocities on the smooth complete wall of $A$, the singleton incident $e^{iz}$ and a fixed closed small $C^1$ chart ball with the additional uniform $C^2$ bound (HR.1). All constants below use only this low geometry, fixed surfaces and indicated impedance bounds unless a higher order is specified. The physical total $U_h$ denotes that for the individual graph, always in its actual fluid. We first give a motion test using the normal energy flux of a difference of actual fields, then a derivative estimate for the Robin functional. The shorter transfer to a whole collection of controls near the rim is included in HF6.

For two graphs put $d=\|h_1-h_2\|_\infty$, $e=\sqrt{\Phi(h_1)}+\sqrt{\Phi(h_2)}$. If $d>0$ is small, use the closed smooth surface $S$ of the reference height $h_1+2d$ **on the entire wall**. This auxiliary measuring surface encloses both materials. In its exterior use $W=U_{h_1}-U_{h_2}$ and set
$$
 \mathcal Q_S(W)=C_0-
         \frac{\Re\int_S\overline W\,\partial_\nu W}
              {\int_S |W|^2},                                    \tag{HF.1}
$$
where $\nu$ points into that exterior. For a sufficiently large fixed $C_0$ this is defined and at least one. There exist $L,C,c>0$ with
$$
                       e\ge c\, d^L \exp(-C\mathcal Q_S(W)).       \tag{HF.2}
$$
Thus at geometrically small losses, an increment not exponentially small must carry a corresponding large negative normal energy flux per unit squared trace. The test uses two fields **at the same plane**, and no corner mode calculations. For example if $\Phi(h_j)\le C' e^{-c'j}$ and $\mathcal Q_S(U_{h_{j+1}}-U_{h_j})\le a j$ with sufficiently small $a$ on the nonzero increments, these increments are exponentially small in sup norm. If also $\log(2+\|h_j\|_{C^m})=o(j)$ for every fixed $m$, then all the fixed derivative costs of this sequence are summable, by interpolation. The same holds with $\mathcal Q_S=o(j)$. HR5 gives eventual smallness of $d$. The conclusion about a smooth physical limit is then as in HR7.

For the derivative estimate fix one bounded transpose-symmetric impedance $C=R+iH$, $H\ge c_H\,\mathrm{Id}$ as in (1), on the fixed $\Sigma$. Write
$$
             T(h)=(H^{1/2}\gamma v_1,H^{1/2}\gamma v_2),
             \qquad \tau=\|T(h)\|_2=\sqrt{\Phi(h)}
$$
in the real Hilbert space of the two complex traces, using the real part of the usual inner product. Here $v_i$ are the two actual Robin solutions. In the rest of the file constants denoted $C$ with or without subscripts in inequalities are numerical bounds, distinct from the impedance.

For $\Lambda\ge2$ use any finite collection of real smooth controls on the reference buried face, with disjoint supporting patches compact in that open face. Each control is supported on a coordinate disk of radius $r_i\ge\Lambda^{-1}$, $r_i\le r_*$ for small fixed $r_*$, has magnitude at least $c_b>0$ on a concentric disk of fixed smaller relative radius and has $C^m$ bounds $K_m r_i^{-m}$ for the finite orders used. Use a fixed regular atlas. For example use translates and dilates of one smooth compact bump. Let $\mathcal X$ be their real span. One may use a different collection at each update. Put
$$
   B=\Lambda\quad\text{in general},\qquad
   B=\min\big(\Lambda,\,\log(2+\Lambda)+R\Lambda\log(2+R\Lambda)\big)
              \quad\text{for patches within distance } R
                         \text{ of }\Gamma,                       \tag{HF.3}
$$
where the second case assumes $\Lambda^{-1}\le R\le R_*$ with $R_*$ fixed small. The distance here can be on the reference wall. Then for all $\xi\in\mathcal X$ at once
$$
      \|DT(h)[\xi]\|_2
         \ge \left(c_1 \exp(-C_1 B)-C_2\tau\Lambda^2\right)
                                                \|\xi\|_\infty .   \tag{HF.4}
$$
This estimate is for the motion of the **whole** trace pair in the Robin problem in the real graph coordinates. The exponential loss uses the full bandwidth in general, and costs only a fixed power of $\Lambda$ for an array at distance $O(1/\Lambda)$ from the seam. No compactness of higher derivatives of the current graphs is used. The fixed low-order bounds of the bumps suffice in (HF.4).

## HF2. Transfer of outgoing information using the normal energy

Let $S$ be any one of the complete walls or the enclosing surfaces in HF1. For small fixed $t\ge0$ let $S_t$ be its outward distance surface, and let $D_t$ be the exterior of $S_t$ truncated at a common large sphere. These charts have uniform collars and $C^{1,1}$ bounds. To see this, the walls are precompact $C^1$ graphs with uniformly Lipschitz gradients in a fixed embedded tube. A sufficiently small fixed displacement along the unit normals is injective by the local quadratic tangent-plane deviation bound with uniform constants, and separation outside the local charts. In a local graph the horizontal projection of a small offset has inverse Lipschitz constant bounded by the gradient Lipschitz bound and small offset. The unit normal of the offset at the shifted point is the original one. Thus the new gradients have uniform Lipschitz bounds as well. The surfaces considered here can be taken smooth, even when no higher derivative bound is available.

For a nonzero homogeneous outgoing solution $W$ exterior to $S$, smooth up to it, put
$$
 H_0(t)=\int_{S_t}|W|^2,\qquad
 D(t)=\Re\int_{S_t}\overline W\,\partial_\nu W,\qquad
 N(t)=C_0-D(t)/H_0(t).
$$
All $H_0(t)>0$ by exterior Dirichlet uniqueness. Uniformly on this interval,
$$
    \|W\|_{L^2(D_t)}^2\le C H_0(t),\qquad
    \|\nabla W\|_{L^2(D_t)}^2\le C H_0(t)-D(t).                    \tag{HF.5}
$$
Indeed solve the zero-Dirichlet outgoing problem with arbitrary volume forcing and use the bilinear Green identity as in HR3. The uniform $H^2$ bound on the dual solution near $S_t$ controls its normal derivative in $L^2$. This gives the first estimate. Apply the energy identity and the nonpositive real part of the outer sphere outgoing operator for the second, using G2 of [flow-glue.md](flow-glue.md). Consequently $N\ge1$ for fixed large $C_0$.

With $A=\int_{S_t}|\partial_\nu W|^2$ and $B_1=\int_{S_t}|\nabla_{\rm tan}W|^2$ we have
$$
       H_0'=2D+O(H_0),\qquad D'=A+B_1-H_0,\qquad
                    |A-B_1|\le C N H_0 .                         \tag{HF.6}
$$
The first identity uses bounded mean curvature and the second follows by differentiating the Green energy on the shrinking exterior, including its fixed outer boundary term. For the inequality extend the unit normal as a vector $X$ with bounded first derivatives in the collar and cut it off before the outer sphere. Take the divergence of
$$
      (|\nabla W|^2-|W|^2)X
             -2\Re\big((X\cdot\nabla\overline W)\nabla W\big).
$$
The equation cancels the Hessian and zeroth-order cross terms. The volume bound is $C\|W\|_{H^1(D_t)}^2$, and on the inner boundary the outward normal of $D_t$ is $-\nu$, so the boundary integral is $A-B_1+H_0$. Use (HF.5). All constants are uniform.

By Cauchy–Schwarz $A\ge D^2/H_0$. Therefore $D'\ge 2D^2/H_0-C N H_0$ and differentiating gives $N'\le C N$. Integration yields for a fixed small $t_0>0$
$$
                        H_0(t_0)\ge H_0(0)e^{-C N(0)}.             \tag{HF.7}
$$
For an upper bound on this same surface, use finite chains of harmonic three-ball estimates as in HR6 between a fixed far ball $B_*$ and points at distance $t_0$ from the wall. Uniform clearance follows by compactness and connectedness, as in that proof. Use (HF.5) on a large enough truncation for the whole chain. The lift $e^s W$ in the fourth coordinate $s$ is harmonic. The mean value estimate at the end gives
$$
      H_0(t_0)^{1/2}
           \le C\|W\|_{L^2(B_*)}^{\sigma} H_0(0)^{(1-\sigma)/2}
$$
for a fixed $\sigma>0$. Combining with (HF.7) gives the transfer inequality
$$
          \|W\|_{L^2(B_*)}\ge c e^{-C\mathcal Q_S(W)}
                                              \|W\|_{L^2(S)}.      \tag{HF.8}
$$
For later use, the uniform exterior Dirichlet solution estimate in $H^1$ from $H^{1/2}(S)$ and Green's identity give
$$
        \mathcal Q_S(W)\le C
           \frac{\|W|_S\|_{H^{1/2}(S)}^2}{\|W|_S\|_{L^2(S)}^2}.   \tag{HF.9}
$$
Indeed the normal trace is bounded in $H^{-1/2}$ by the local energy using trace lifts.

## HF3. Boundary scaling and nonvanishing of the physical pressure

At a point $P$ of any original graph wall write
$$
          M(P,r)=\left(r^{-3}
            \int_{G_A\cap B(P,r)}|U_A|^2\right)^{1/2}.
$$
Uniformly for $0<r\le r_*$ one has
$$
       M(P,r)\ge c r^{L_0},\qquad
       M(P,Rr)\le C R^{L_0}M(P,r)
                      \quad (R\ge1,\ Rr\le r_*).                  \tag{HF.10}
$$
This follows from the bounded four-dimensional frequency in HR4, applied also to the imaginary component, nontrivial by the prescribed sine at infinity. More explicitly on each flattened hemisphere $H_0'(r)/H_0(r)$ is at most $C/r$, with a uniform positive lower bound for $H_0$ at a fixed scale in the sense of HR4. Integrating gives a lower power bound and a doubling bound on the surface integrals, hence on the half-ball integrals by radial integration. The charts are uniformly bi-Lipschitz and the extra coordinate has lift $e^\tau$. The integral on a half ball of radius $s$ is therefore at most $Cs$ times the physical integral on $B(P,Cs)$ and at least $cs$ times the one on $B(P,cs)$. Comparing fixed radius factors proves (HF.10) after changing constants.

Consequently along any sequence $r\to0$, the fields
$$
               U_A(P+rX)/M(P,r)
$$
have subsequences converging on bounded patches of the limiting fluid half-space to nonzero harmonic functions vanishing on its plane wall. Use rotations converging along the subsequence if needed. In the scaled coordinates the graph gradients approach those of a plane and their Lipschitz constants tend to zero. Local $H^2$ bounds on the scaled fields follow from (HF.10) by Caccioppoli and the estimates in HR3 up to the zero wall. Flattening locally, compactness gives strong $H^1$ and uniform convergence on smaller closed patches, with normal derivatives converging in $L^2$ on the plane charts by the trace bound on gradients and compactness. Nontriviality follows from the unit $L^2$ normalization over the scaled unit ball. A diagonal limit on the entire half-space has polynomial growth in ball $L^2$ by (HF.10). Its odd reflection is harmonic by the zero trace and reflection in a plane. The resulting entire harmonic function is a polynomial by interior derivative estimates on arbitrarily large balls.

Write $q_A=\partial_\nu U_A$ on its complete wall. On physical wall disks of radius comparable to $r$ about $P$, the scaled pressure $r q_A/M(P,r)$ has uniformly bounded $H^{1/2}$ norm in unit-scale charts, and its $L^2$ norm is bounded below on each fixed smaller concentric disk. The upper estimate is the preceding local $H^2$ bound. Failure of the lower estimate at scales tending to zero would give a nonzero limit with zero Cauchy data on a plane patch, which is impossible. This proves the estimates for all sufficiently small fixed $r_*$ with constants depending on the chosen smaller fraction. The disks may also be images of fixed reference disks since the charts and their inverses have uniform bounds. This controls the pressure even at individual pressure zeros and at the seam.

## HF4. The height difference cannot be hidden immediately outside the walls

We prove
$$
                  \|U_{h_1}-U_{h_2}\|_{L^2(S)}\ge c\,d^L          \tag{HF.11}
$$
for small $d>0$. Choose a point $P_0$ of maximum absolute reference gap. Let $P_i=P_0+h_i(P_0)n_0(P_0)$, $M_*=\max_i M_i(P_i,d)$. It suffices by (HF.10) to show the lower bound $c d^{3/2} M_*$. Otherwise take a sequence $d\to0$ with the trace divided by this quantity tending to zero.

Center at $P_2$ and scale by $d$ dividing both fields by $M_*$. After subselection the two scaled walls are parallel planes in the limit. In fact $\nabla(h_1-h_2)=0$ at $P_0$ and the limiting normals coincide by the uniform chart bounds. The displacement of the centers in scaled units is $\pm n_0(P_0)$, whose projection onto the limiting fluid normal is bounded away from zero. The measuring surface also tends to a parallel plane, strictly farther into the common fluid because its height is $h_1+2d$ with $h_1-h_2=\pm d$ at that point. These assertions use the signed maximum only at the chosen center. The measuring surface is the one in HF1 for either sign.

By HF3 the limiting fields on the half-spaces are harmonic polynomials with zero traces on the respective planes, and at least one is nonzero by normalization. Their difference tends to zero in $L^2$ on any compact ball strictly outside the limiting measuring plane. Indeed (HF.5) for the unscaled difference on the exterior of $S$ bounds the scaled norm by the assumed trace divided by $d^{3/2}M_*$. Thus the polynomials agree identically. A harmonic polynomial vanishing on a plane is odd across it, by uniqueness of the two Cauchy data for reflection. Oddness across two distinct parallel planes implies periodicity under their doubled separation. A polynomial with that period is independent of the normal variable and hence zero by the trace. This contradiction proves (HF.11).

Apply (HF.8) to this same difference and use HR3 on $B_*$. This proves (HF.2). If the flux budget of HF1 holds, then $d^L\le C\exp((-c'/2+Ca)j)$ for all sufficiently late nonzero increments, giving the claimed conclusion. In this argument the auxiliary surface is used only to observe the difference. No change of either scattering problem is made.

## HF5. A true outgoing derivative and a bound on its flux quotient

Let $\xi\in\mathcal X$ be a real graph variation, $q_A$ as above and $n_A$ the fluid normal of the current graph. The Eulerian derivative $W_\xi$ of the individual total is the homogeneous outgoing solution with Dirichlet data
$$
       f_\xi=-(n_A\cdot n_0)\xi q_A \quad\text{on the moving part},
       \qquad f_\xi=0\quad\text{on the rest}.                     \tag{HF.12}
$$
The factors from the reference graph are evaluated at the reference footpoint. This follows by pulling the exterior equation back by the graph variation, differentiating the invertible truncated form and subtracting the material transport. On compact fluid subsets the equation has fixed coefficients. On the zero wall only the normal derivative contributes. The outer sphere is fixed and the incident wave unchanged.

For a bump with amplitude $a_i$ in $\xi$ and center $P_i$ on the actual wall, put $M_i=M(P_i,r_i)$. The estimates in HF3 give
$$
 \|f_\xi\|_{2}^2\ge c\sum_i |a_i|^2 M_i^2,\qquad
 \|f_\xi\|_{H^{1/2}}^2\le C\sum_i r_i^{-1}|a_i|^2 M_i^2 .         \tag{HF.13}
$$
For the first inequality use the lower pressure estimate and the fixed lower bound on the cosine of the normal angle. For the second, on a larger coordinate patch at unit scale multiply the scaled pressure by the scaled bump and the normal cosine. This costs a uniform factor in $H^{1/2}$ by the Lipschitz multiplier estimate. Extend by zero from the enlarged patch, using the fixed separation between the bump support and the patch boundary in scaled coordinates. Scaling back in surface dimension two gives the displayed $r_i^{-1}$ in the squared norm, since the physical pressure scale is $M_i/r_i$. Finally sum using disjoint supports. In the double integral for the fractional seminorm the squared difference at two points is bounded by twice the sum for the individual bumps, as at most two indices are involved. Thus no multiplicative factor counting the number of controls occurs.

Equations (HF.9), (HF.10) and (HF.13) yield for $\xi\ne0$
$$
 \mathcal Q_{\partial A}(W_\xi)\le C\Lambda,\qquad
           \|f_\xi\|_2\ge c\Lambda^{-L_0}\|\xi\|_\infty .
$$
By (HF.8), for a fixed large ball $B_D$ containing $B_*$, the relevant collar neighborhoods and $O$,
$$
       \|W_\xi\|_{L^2(E\cap B_D)}
             \ge c \exp(-C\Lambda)\|\xi\|_\infty .                \tag{HF.14}
$$
Here the polynomial lower factor was absorbed into the exponential. The signed pressure multiplier on the actual wall is essential. In particular a pointwise lower bound on $|q_A|$ has not been assumed.

## HF6. A closer observation for controls near the rim

Suppose all supporting disks are in the indicated $R$ collar. We prove
$$
   D_E:=\|W_\xi\|_{L^2(E\cap B_D)}
       \ge c\sqrt R\,\exp\big(-C R\Lambda\log(2+R\Lambda)\big)
                                                   \|f_\xi\|_2 . \tag{HF.15}
$$
This permits large $\Lambda$ for controls approaching the seam. Write $W=W_\xi$, $f=f_\xi\ne0$ and use exterior normal coordinates $P+s n(P)$ on the current complete wall. By (HF.5) and the quotient bound in HF5,
$$
                  \|\nabla W\|_{L^2(D_0)}\le C\sqrt\Lambda\|f\|_2 .
$$
Thus for $t=c_3/\Lambda$, $t\le s\le2t$, the difference of the trace at distance $s$ and $f$ in the base $L^2$ norm is at most $C\sqrt{s\Lambda}\|f\|_2$ by normal integration and the Jacobian bound. Choose $c_3>0$ sufficiently small. At least a fixed fraction of the squared trace norm remains over the support of $f$ at each such distance. Also $H_0'(s)\le C H_0(s)$ from (HF.5)–(HF.6), so the entire squared trace on any parallel surface within distance $C_4 R$ is at most $C\|f\|_2^2$. Here $C_4$ is any required fixed constant, decreasing $R_*$ as needed.

For detail on the summation over tangent balls take a maximal separated net $P_i$ in the support of $f$ at spacing $\eta\sqrt{Rt}$, with small fixed $\eta$. Let $C_i=P_i+R n(P_i)$, viewed also at extra coordinate zero in four dimensions. The balls $B(C_i,R)$ are in the lifted fluid by uniform wall curvature and reach. For a footpoint $P$ nearest $P_i$, $t\le s\le2t$ and $|\sigma|\le t/4$ one has
$$
             (P+s n(P),\sigma)\in B(C_i,R-c_4 t)
$$
for fixed $c_4>0$. Indeed the squared distance is at most $(R-s)^2+C|P-P_i|^2+\sigma^2$ by the quadratic tangent-plane deviation and Lipschitz normals. Use $t/R\le c_3$ and the net spacing.

For each $i$ there is a ball of radius $c_5 R$ in the lifted $E$ within $C_5 R$ of $C_i$, and a chain with uniformly bounded number of balls and radii comparable to $R$ joining it to $C_i$ inside the lifted fluid. Here one can use coordinates at a nearest rim point with the two orthogonal normals as axes into the exterior quadrant. The base wall is the first coordinate zero to first order and $E$ lies on the positive sides of both faces. The original complete wall of the moving graph has the very same first-order plane at the rim with uniform quadratic remainder. $P_i$ lies within $C R$ of that point, so $C_i$ has first coordinate $R+O(R^2)$. A point at coordinates $(2R,2R)$ along those axes, with other coordinates zero relative to the rim point, has a ball of radius $c_5 R$ in $E$. The straight segment to it from $C_i$ stays a distance at least $c R$ inside the individual fluid by the same quadratic estimates. This proves the asserted chain with uniform constants.

Put $V=e^\sigma W$ for the harmonic lift. Let $E_i$ be its squared $L^2$ norm on the small ball just given in the lifted $E$, and $A_i$ its squared norm in the lifted individual fluid inside $B(C_i,C_6 R)$, with $C_6$ fixed large enough for all the preceding balls. Three-ball interpolation along the chain with the bound $A_i$ reaches a concentric inner ball at $C_i$ of radius $c_6 R$ with a fixed positive exponent on $E_i$. Interpolate from that radius to $R$ at $C_i$, as in HR6. The exponent at $R-c_4 t$ is at least $c_7 t/R$. Since $E_i\le A_i$, the same smaller exponent $\theta=c_7 t/R$ works for every index. Thus
$$
        \int_{B(C_i,R-c_4 t)} |V|^2
                                 \le C E_i^\theta A_i^{1-\theta}.
$$
The enlarged balls have overlap at most $C R/t$ by the separation of the footpoints on a uniformly regular two-dimensional wall. Indeed for each contributing center its footpoint lies within $C R$ of the observation point, and packing at the above spacing gives that count. Integrating first in the extra coordinate of length $O(R)$ and using the parallel-surface bounds on a collar of depth $O(R)$ gives
$$
            \sum A_i\le C R^3\|f\|_2^2/t,\qquad
            \sum E_i\le C R^2 D_E^2/t.
$$
The intermediate balls cover the lifted trace layer described above, whose squared norm is at least $c t^2\|f\|_2^2$. Summing by Hölder's inequality therefore gives
$$
             c(t/R)^3\le
                     \left(\frac{D_E^2}{R\|f\|_2^2}\right)^\theta .
$$
This proves (HF.15). It is important here that the observed $E$ is the actual common exterior and that the trace at depth $s$ is controlled on the supporting patch itself. Combining the estimate with (HF.13) and $R\ge\Lambda^{-1}$ proves (HF.14) with $\Lambda$ in its exponent replaced by the smaller quantity in (HF.3).

## HF7. Passage to the true Robin derivative

Let $p$ now denote an arbitrary $L^2$ volume test supported in $E\cap B_D$, and $\varphi_h$ the zero-boundary outgoing solution on $G_A$ of $(-\Delta-1)\varphi_h=p$. For $t=\gamma v_1+i\gamma v_2$ the bilinear identity used in HR3 expresses
$$
                   \int_E (U_h-Z)p
$$
as a sum of the two interface pairings of $t,Ct$ with $\partial_\nu\varphi_h,\varphi_h$, with signs fixed by the Green identity. In particular the signs have no effect on estimating the derivative. We need the uniform derivative bound
$$
 \|\dot\varphi_h\|_{L^2(\Sigma)}
      +\|\partial_\nu\dot\varphi_h\|_{L^2(\Sigma)}
                   \le C\|\xi\|_{C^2}\|p\|_2.                    \tag{HF.16}
$$

For this bound use a material motion supported away from $E$ and the test surface. A velocity $\xi$ compactly supported on the buried arm admits such an extension $X$ with
$$
               \|X\|_{C^j}\le C\|\xi\|_{C^j},\qquad j=1,2 .
$$
In the reference normal tube of HR1 take $\xi(P)n_0(P)$ multiplied by a smooth cutoff of $(t-h(P))/d_\Gamma(P)$ equal to one at zero with small fixed width. Use smooth inward face distance $d_\Gamma$ near the seam, continued as a small positive bounded scale elsewhere. Differentiate the cutoff explicitly. On its support each derivative costs at most one inverse power of $d_\Gamma$ with the fixed $C^2$ geometry bounds. These powers are absorbed by vanishing at the seam, using $|\nabla^a \xi|\le C\|\xi\|_{C^j}d_\Gamma^{j-a}$ for $a\le j$. The supported displacement stays away from $E$ by the safe chart margins. Extend by zero elsewhere. The map $\mathrm{Id}+\varepsilon X$ gives exactly the reference change $h+\varepsilon\xi$ on the wall. It is the identity near $\Sigma$ for each fixed such $\xi$.

Pull back the dual problem by this motion. Its source is unchanged, including for volume data arbitrarily near $\Sigma$ inside $E$. The material derivative has zero Dirichlet data and the same homogeneous outer condition. Its forcing consists of the divergence of first derivatives of $X$ times the first derivatives of $\varphi_h$ and the differentiated mass term. In $L^2$ this is bounded by $C\|\xi\|_{C^2}\|p\|_2$ using HR3 and the stated extension. Uniform $H^2$ estimates now give (HF.16), since the derivative on $\Sigma$ is the material one. This avoids assuming a uniform extra derivative of the wall to differentiate the physical normal data directly.

The Robin map itself has uniform first and second variation estimates in $C^1$ graph directions in this neighborhood. Indeed the pullback fixes $\Sigma$ and the load, and differentiating the transformed form uses only first spatial derivatives of the motion. The state inverses are uniformly bounded by the $C^1$ compactness of the closures, continuity of the pulled-back forms and uniqueness at every Lipschitz limit. Uniqueness follows from the imaginary-part identity, the open-face zero Cauchy data and connectedness as in (R1). The fixed $C$ is used throughout. The room charts can be chosen with Lipschitz extensions as in HR1, uniformly continuous in $C^1$ height into the Lipschitz norm. For example in the supported extension formula above replace the numerator of the cutoff argument by the reference signed distance $t$ and use $h$ itself for the displacement from zero. On the small $C^1$ ball this is a bi-Lipschitz identification fixing $\Sigma$. Differentiating the inverse by the form identity yields, for small supported $\xi$ with uniform chart margins,
$$
     \|T(h+\xi)-T(h)-DT(h)[\xi]\|_2
                                  \le C\|\xi\|_{C^1}^2 .         \tag{HF.17}
$$
This same estimate holds on a slightly larger closed safe ball with fixed larger low-order bounds.

Differentiating the dual identity and using (HF.16) gives
$$
      \|W_\xi\|_{L^2(E\cap B_D)}\le
             C\left(\|DT(h)[\xi]\|_2+\tau\|\xi\|_{C^2}\right).
$$
Here both $\|t\|_2\le C\tau$ and $\|\dot t\|_2\le C\|DT(h)[\xi]\|_2$ follow from the fixed dissipative bound. The two real input solutions were retained separately on the right. The left side is the physical derivative because all tests are in the fixed exterior. Using HF5–HF6 and $\|\xi\|_{C^2}\le C\Lambda^2\|\xi\|_\infty$ gives (HF.4).

## HF8. A full nonlinear update and a scalar obstruction left by the projection

Here is a cost implication using a whole finite array at a time. Fix $0\le\beta<1$, $c_*>0$ and choose
$$
                      0<\eta<\min(1/2,1-\beta).
$$
Choose a positive function $\Lambda_{\max}(\tau)\ge2$ with $\log\Lambda_{\max}(\tau)=o(|\log\tau|)$ toward zero. At each positive small state use any array of HF1 with common bump bounds, obeying
$$
        \Lambda\le\Lambda_{\max}(\tau),\qquad
                    C_1 B\le\eta|\log\tau|.                      \tag{HF.18}
$$
Thus away from the seam one can use a sufficiently small multiple of $|\log\tau|$ for $\Lambda$. In the moving collar $R=O(1/\Lambda)$ one can use every subpower choice up to the selected maximum when $\tau$ is small. By (HF.4) the current map $D=DT(h)|_{\mathcal X}$ is injective with
$$
               \|D\xi\|_2\ge c\,\tau^\eta\|\xi\|_\infty .
$$
Let $P$ be the real orthogonal projection onto its range in the whole real Hilbert space of the two complex traces, and put
$$
             \rho=\frac{\|P T(h)\|_2}{\tau}.
$$
This is a measured alignment using the **actual** solutions and shape derivatives. Choose the unique real $\xi\in\mathcal X$ satisfying
$$
                          D\xi=-P T(h) .
$$
For each fixed $m$,
$$
               \|\xi\|_{C^m}\le C_m\Lambda^m \rho\tau^{1-\eta}.    \tag{HF.19}
$$
With uniform room to keep the chart, use the entire increment. By (HF.17) its recomputed trace differs from $T(h)-P T(h)$ by at most
$$
            C\Lambda^2\rho^2\tau^{2-2\eta}=o(1)\rho^2\tau
$$
uniformly in the choice of array and in $\rho$. Since the projected residual has norm $\tau\sqrt{1-\rho^2}$, the exact nonlinear loss satisfies
$$
                 \Phi(h+\xi)\le (1-\rho^2/2)\Phi(h).              \tag{HF.20}
$$
These statements include arbitrarily small positive $\rho$. The zero projection gives no update.

Suppose the starting state has a fixed positive low-order margin inside the bounds of HR1, and at each positive iterate some admissible array gives
$$
                              \rho\ge c_*\tau^\beta .              \tag{HF.21}
$$
Then for all sufficiently small starting $\tau_0$ depending only on the fixed bounds, margin, parameters and maximum function, the iteration yields a smooth physical match. Here are the details of the bootstrap. Use slightly larger low-order bounds for the estimates, still inside the safe geometry regime. For consecutive steps whose **starting** errors lie in $a/2<\tau\le a$, (HF.20) gives $\sum\rho^2\le8$ by telescoping even when the final step leaves that range. By (HF.21) there can be only finitely many such steps and $\sum\rho\le C a^{-\beta}$. The sum of the $C^m$ costs in that range is therefore at most
$$
            C_m\,a^{1-\eta-\beta}
                   \sup_{a/2<t\le a}\Lambda_{\max}(t)^m.           \tag{HF.22}
$$
These are summable over $a=2^{-j}\tau_0$ for every fixed $m$. For $m\le2$ the bound tends to zero with $\tau_0$. Take the starting threshold so that their total is less than half the low-order margin and the single-step bound (HF.19) fits the remaining half. Inductively the next motion then stays within the larger chart and all estimates apply. This uses no high-order bounds on the current graphs. The limit is smooth in all reference norms. The actual fields and geometry at the limit meet the physical conclusion of HR7. A finite exact zero already gives the same conclusion.

Thus on a ball known to have no smooth completion, a sufficiently small starting state with the indicated low-order margin cannot sustain (HF.21) along this iteration. Even if arrays are chosen adaptively, either its verified projection inequality fails, or one of the stipulated starting hypotheses was absent. The proof gives a uniform nonlinear gain once the projection is large enough. In particular it removes the need to estimate a further singular value of the array or higher norms of future walls by assumption. It does **not** show that (HF.21) is true for the actual residuals on a successful trajectory. Injection and a lower bound on the response of every input do not exclude a residual orthogonal to the entire range. The estimates give no authority to replace (HF.21) by rank or by a finite number of favorable experimental readings.
