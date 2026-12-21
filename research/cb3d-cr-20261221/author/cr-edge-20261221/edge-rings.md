# Whole transverse zero rings of the continued field, with sign obstructions between them

## R1. Statement

Keep the physical notation of Theorems S, B and G. The incident plane wave is fixed with coefficient one throughout. The following construction concerns the true extension of $Z$ using the unbounded common fluid as its initial domain. In particular a zero of this extension on the buried wall is not identified with a value of the total for the smooth material unless the physical match is proved.

**Theorem R.** There exist finite legal completed pairs with the geometric and spectral properties of S, the fixed strip property of B, and the following simultaneous features.

* The whole open exposed face is analytic with no rotational open patch. The physical exterior has no logarithms at any order along the whole edge. Its two leading pressure directions, the full Dirichlet doublet in the difference chamber, and the invertible two-by-two projection of the true pressure all have the properties in S.
* On a full negative collar the installed buried wall is the regular first-phase branch (B4) with a fixed phase. Both real phases of the continuation vanish simultaneously along infinitely many disjoint embedded real analytic closed curves on this **same** wall. Each goes once around the circle in the meridian coordinate $\theta$, and they converge to the edge. On each curve the gradients of the two real phases in three-space are independent. In particular these are genuine transverse nodal lines in the continuation.
* Each of these rings lies between two constant-$u$ sections of the first-phase branch where the other phase has strictly opposite signs on the **whole** circle. Thus no smooth matching completion of this exterior exists by Theorem B, even if the negative graph, topology and chamber spectrum may be redesigned. The residual on that branch is flat at the seam. The obstruction remains a true second-phase one, despite the infinitely many complete rings.

The scales can be made to decay faster than any prescribed sequence of positive upper bounds. No positive lower density is asserted. It is the strict transverse derivative at each zero and the sign information between zeros that enforce the exclusion. This example does not give vanishing on an entire open surface.

The construction below can use the $J$-even outer version of O, dropping $J$ on the buried side for the projection as in O8. It also works under sufficiently small initial non-$J$ changes with the transport charts of the nonsymmetric version. We give both versions.

## R2. The scale of a probe after previous exact logarithm corrections

Work in the fixed reference and analytic strip spaces of B2 with the wider sectors of G2. At a finite step $m=6,10,14,\ldots$, set
$$
                   N=m+4,\qquad k_p=m+1 .
$$
Here $k_p$ denotes a pulse exponent, with physical wave number still one. Suppose the geometry has been calibrated through degree $N$, with the correction map $R_m$ of C4, adapted in S and B. Use $c$ for its current true degree-two center coefficient. Consider adding a positive reference displacement
$$
       P_\delta(X)=\delta^{k_p}
            \sum_j D_j^*(X)\chi_j(U_*/\delta).                \tag{R1}
$$
Here the list is finite, $D_j$ are real trigonometric polynomials, $D_j^*$ their regularizations by the $T_l$ of (S5), with the smoothing of G2. The real profiles are real polynomial multiples of
$\chi_*(s)=\exp(-s^{1/3}-s^{-1/3})$.
No moment conditions on these particular profiles are needed. The negative arm is left unchanged by the bare pulse. For notational simplicity formulas for a single summand below are added over $j$ when there are several. Every such input is flat at the seam.

In the chart use the physical control $P_\delta+R_m(P_\delta)$, so all the previous compatibility rows still vanish. The displacement $P_\delta$ is $O(\delta)$ in the $m$-radial-derivative input with every prescribed angular order on the fixed strip, and small in the sector supremum and away from the seam by S4. Thus the construction is possible, and the old controls in $R_m(P_\delta)$ tend to zero in every fixed higher norm by the chart estimates. In particular they tend to zero in all required finite angular and radial norms on smaller complex sectors, since they consist of finitely many previously fixed extensions and pulses. Call the shape including just these old adjustments the **baseline**, with field $W_b$ and leading coefficient $c_b$, and the shape including also (R1) the **new shape**, with field $W_+$. Both are actual physical exteriors. Their wall jets agree exactly to all orders by the reference construction (S3). The baseline need not itself have its previous logarithms removed.

We require a bound on the baseline field along the formally continued graph at the target scale. This is crucial because graph corrections of order $O(\delta)$ are much larger than the final signal.

Write $H_{[N]}(u,\theta)$ for the Taylor polynomial of the baseline positive graph through degree $N$. For $r$ on a fixed compact interval of small positive scaled radii we claim
$$
 W_b\big(-\delta r,H_{[N]}(-\delta r,\theta),\theta\big)
                       =O(\delta^{N+1/2}).                   \tag{R2}
$$
The continuation here is the physical-side branch of B. The estimate includes fixed derivatives in scaled $r$ and in $\theta$.

To see this, the sector and energy bounds of G4 apply to the varying baselines and at exponent $k_p$ with the rescaled amplitude $\varepsilon=\delta^{k_p-1}$. They require a fixed small complex amplitude disk for the displacement $\varepsilon\delta \sum D_j^*\chi_j$. The estimates on the reference and translated charts are uniform because the baseline corrections are small in all the required finite real and complex norms. In particular in the scaled tube the full field has angular energy bounds $O(\delta^2)$ at every fixed required order on this amplitude disk. Apply the finite-order scaled edge extraction as in S4, now through degree $N$. The scaled charts have uniform required derivative bounds since the baseline graphs are uniformly smooth and the amplitude displacement in scaled coordinates is uniformly smooth and flat at zero. These facts hold on a fixed angular strip or a strictly smaller one for the estimates. Consequently every free coefficient of degree $l\le m$ changes by at most
$$
         C\delta^{k_p+1-l}(1+|\log\delta|)^C                 \tag{R3}
$$
between baseline and new shape. Indeed the analytic scaled coefficient is $O(\delta^2)$, the Cauchy difference costs an additional $O(\delta^{k_p-1})$, the undoing of the radial degree costs $\delta^{-l}$, and the log-degree-zero coefficient may include powers of $\log\delta$ from undoing the log scaling. No term from that conversion is dropped.

For each graph form the ordinary polynomial recursion with free values given by the **actual** log-degree-zero coefficients, omitting all lower logarithmic parts when constructing this auxiliary polynomial. The trace at any resonance $l$ is a finite differential expression using just the graph jets and free coefficients of degrees through $l-4$. On the new shape it vanishes through $N$. By (R3), the trace errors for the baseline are thus at most
$$
       C\delta^{k_p+5-l}(1+|\log\delta|)^C,\qquad l\le N        \tag{R4}
$$
at every resonance. The underlying steps are finite and bounded in the required angular norms on a smaller strip. There is no assertion of a uniform estimate as $m$ increases.

Let $W^{\rm pol}$ be the local holomorphic (A6) solution obtained from this auxiliary polynomial for the baseline, using its characteristic truncation through $N$. The polynomial is the Taylor series of the solution through $N$ by (E3) and the choice of characteristic data. This solution is uniformly bounded on a fixed smaller complex neighborhood since its data through this fixed order have uniform angular strip bounds. The actual field expansion through $N$ differs from the polynomial in degree $l$ by at most the right side of (R4) in every log coefficient, allowing different constants and log powers. To verify this, solve (E13) successively. At a nonresonant degree the difference is a fixed linear function of earlier differences and their angular derivatives, since the polynomial trace equation there holds. At a resonant degree the new inhomogeneous boundary discrepancy is exactly the auxiliary trace (R4), in addition to lower-order differences, and the constants at the center of log degree zero agree by definition. The ODE inverse with this convention is bounded on each finite collection of angular factors and log polynomials arising in the recursion. Earlier errors only have higher powers of $\delta$. This proves the assertion by induction. Differences below order two vanish.

Here are details on transferring the estimate to the negative rays. For $0<r_{\rm ph}\le C_0\delta$ in the initial real wedge, the field $W_b-W^{\rm pol}$ on a scaled annulus has size bounded by
$$
 C r_{\rm ph}^{N+1/2}
     +\sum_{l=2}^N C\delta^{k_p+5-l}
           (1+|\log\delta|+|\log r_{\rm ph}|)^C r_{\rm ph}^{l}.
                                                                    \tag{R5}
$$
This holds with energy, any needed fixed derivatives and on a smaller angular translation disk by the uniform finite extraction proof of B3. As $k_p+5=N+2$, it is bounded by $C\delta^{N+1/2}(r_{\rm ph}/\delta)$, since the logarithmic factors can be absorbed. The traces of the difference are the negatives of those of $W^{\rm pol}$, which are analytic functions of the complex meridian parameter in the wide sectors. On the actual positive arm these traces have Taylor coefficients (R4) at the resonances and zero at nonresonances through degree $N$, with uniform $O(|u|^{N+1})$ remainder by the full graph asymptotics. Thus they have the same bound as (R5) on the wider sectors, with analytic-size scaled derivative estimates by the Cauchy inequalities.

Subtract an equal-trace lift in the polar chart to apply the analytic annular estimates of B3. Its scaled source has the same power bound by the preceding holomorphy. Formula (A5) for the difference of the two homogeneous fields then gives initial characteristic data of size $O(\delta^{N+1/2})$ on a disk sector of radius $C_1\delta$ with $C_1>0$ small. The extra factor $r_{\rm ph}/\delta$ in the input bound pays for the radial integral with one inverse radius. In (A9) add the nonzero trace $Y(w,w)$ to the right side. The diagonal trace is given by the indicated analytic continuation of $-W^{\rm pol}$ on the graph, with the same bound. Thus (A10)–(A13) give the bound after each of the two adjacent turns as well. Reconstruct the product solution by (A6) on both sides. This controls $W_b-W^{\rm pol}$ on the negative ray at the indicated size, including scaled derivatives by Cauchy on compact smaller sectors. Finally $W^{\rm pol}$ there on the truncated Taylor graph is $O(\delta^{N+1})$ plus the errors (R4) times the corresponding radial powers by the ordinary polynomial trace. This proves (R2). In particular, earlier adjustments to the physical field have not left a larger uncancelled term in this test.

## R3. The full-circle limit

Use G4's variables $s=u/\delta,v=a/\delta$, $p=v+is,q=v-is$. For one term in (R1) put
$$
 g(s)=-2s\chi(s),\qquad M(r)=\Im\int_0^{ir}g(z)\,dz.
$$
Write $\mathcal U$ for the real limiting harmonic field with both positive-ray traces $g$, including its analytic continuation from G4. Define
$$
 Y_\delta=\delta^{-k_p-1}(W_+-W_b)(\delta s,\delta v,\theta).
$$
The G4 argument gives
$$
             Y_\delta\to c(\theta)D(\theta)\mathcal U(s,v)     \tag{R6}
$$
with the same compact scaled sector and derivative assertions. For a finite list the right side is summed over the list. In fact the new amplitude substitution $\varepsilon=\delta^{k_p-1}$ gives a remainder of order $O(\delta^{k_p-1})$ after division, and each scaled first coefficient converges as before by the finite-energy limit. The reference geometry of the moving baseline has the same flat coordinate corrections in (S3). Its free coefficient $c_b$ tends to $c$ in the needed norms. Local uniformity of the scaled sector constants can always be arranged for a finite set of profiles by reducing the auxiliary complex amplitude radius. In particular the scaled meridian testing interval can be chosen before fixing a finite linear combination of profiles: on a fixed initial scaled collar the small-amplitude sector bounds are restored by making that auxiliary radius small enough.

Take the imaginary projection
$$
                I_\delta=\Im(\overline{c_b}Y_\delta).
$$
On complex variables this notation means the holomorphic continuation of the real-slice formula by conjugating the reflected arguments. For example the conjugate of $Y(p,q,\theta)$ on the real slice is extended by $\overline{Y(\bar q,\bar p,\bar\theta)}$. Thus $I_\delta=o(1)$ including scaled derivatives by (R6), since the limiting harmonic profiles are real on the real slice. Define $\omega=\Im(\bar c c')$ for the limiting geometry at the start of the step.

We first compute the two boundary terms which were zero for the fixed-meridian probe of G. On the positive face, in the current physical coordinate, the displacement is $\delta^{k_p}\chi(s)D(\theta)$ in $a$ up to an error smaller than every power of $\delta$. The same holds for the reflected face in $u$. This follows from (S3) and (S11) also in the complex sector on compact scaled annuli. Indeed the reference and current labels differ by flat terms, with the same bounds under fixed scaled differentiations and on smaller strips. Both profiles and graph parameters are holomorphic there. The wall equations continue to the angular ranges used in the product semicircle of G5 by analytic identity, so this comparison applies to those traces too. At the baseline wall, Taylor expansion of the exact new zero trace gives
$$
  Y_\delta(s,H_b(\delta s,\theta)/\delta,\theta)
     =-\delta^{-1}D(\theta)\chi(s)
              (W_b)_a(\delta s,H_b(\delta s,\theta),\theta)
                        +O(\delta^{k_p-1}),                  \tag{R7}
$$
where here $H_b$ denotes the actual positive baseline graph. In (R7) the replacement of the derivative of the new field by the old one costs $O(\delta^{k_p-1})$ by (R6), and the quadratic displacement term has the same bound by the scaled field derivative estimates. The identity and estimates hold on the indicated scaled annuli since the whole trace comparison is within the product continuation domains.

The actual wall derivative through this order is
$$
          (W_b)_a=2c_b\delta s
                     -\delta^3s^3 L_0c_b/6+O(\delta^4).
$$
This uses only the first four homogeneous terms in (P.10), valid on the needed complex arcs by the finite-order argument of B3 including degree five. The scaled shift of the wall itself from the axis is $O(\delta^2)$ by the fixed five-jet. Since the meridian derivatives of $I_\delta$ are $o(1)$, replacing the wall by its limiting ray costs $o(\delta^2)$ in this projection. The reflected calculation is identical. We obtain
$$
 \begin{aligned}
 \delta^{-2} I_\delta(s,0,\theta)&\longrightarrow B(s,\theta)
          &&\text{in the variables }(s,v),\\
 \delta^{-2} I_\delta(p,p,\theta)&\longrightarrow B(p,\theta)
          &&\text{in the variables }(p,q),\\
 B(s,\theta)&=-\frac{\omega' D}{12 b^2}\,s^2 g(s).
 \end{aligned}                                                 \tag{R8}
$$
Here $\Im(\bar c L_0 c)=\omega'/b^2$. The second line includes the complex semicircle.

Now use $G_\delta(p,q,\theta)=I_\delta(p,q,\theta)+I_\delta(q,p,\theta)$. As in (G8) one must differentiate the **unprojected** equation in angle before taking the imaginary projection. The limit is
$$
  4\delta^{-2}\partial_p\partial_q G_\delta
    \longrightarrow
      -\frac{\omega'D+2\omega D'}{b^2}\big(g(p)+g(q)\big),      \tag{R9}
$$
by $\Im(\bar c(cD)'')=\omega'D+2\omega D'$. The coefficients of the terms without angular derivatives are real on the real slice and multiply a projection tending to zero. The product identity for the limiting harmonic function from G5 also gives
$$
        \mathcal U(-r,0)=2\Re g(ir)-g(r),\qquad
                      M'(r)=\Re g(ir).                       \tag{R10}
$$
Integrate (R9) on the product of right semicircles as in (G8). Now include both diagonal terms from (R8) and subtract the positive-$s$ term $B(r,\theta)$. In meridian variables this gives
$$
 \delta^{-2}I_\delta(-r,0,\theta)\ \longrightarrow\
   \frac{r^2\omega'D}{12b^2}\big(2\Re g(ir)+g(r)\big)
       -\frac r{b^2}(\omega'D+2\omega D') M(r).                 \tag{R11}
$$

It remains to account for the shift of the **first-phase root**, since (R11) is measured at a ray in the new geometry. Use the same fixed phase $\xi_0$ throughout the construction, chosen with positive leading real projection on the entire circle as in G3. Denote the new first-phase root by $H_-^+$ and the residual there by $\mathcal R_+$. The baseline comparison point has $a_0=H_{[N]}(-\delta r,\theta)$ and $a_0/\delta=O(\delta^2)$. Formula (R2) makes the baseline value negligible since $N=k_p+3$. Equations (R6) and (B3), followed by implicit inversion of the real projection, give
$$
        H_-^+(-\delta r,\theta)-a_0
          =\frac{\delta^{k_p}}{2r}D(\theta)\mathcal U(-r,0)
                                     +o(\delta^{k_p}).        \tag{R12}
$$
The leading coefficient $c$ divides out here because the leading change is a real multiple of $c$ on the real slice. This calculation also follows by applying the implicit function theorem to the divided displacement in (R12), whose real projected coefficient tends to $-2r\Re(\bar\xi_0 c)$.

In the imaginary projection against $c_b$ the derivative of $W_b$ in $a$ at $a_0$ is
$$
                    \frac{\delta^3 r^3\omega'}{6 b^2}
                          +o(\delta^3).
$$
This is the degree-four wall derivative continued to the negative side, where the leading degree-two derivative has zero imaginary projection. Using $H_{[N]}$ in this formula is permitted since only terms through the cubic wall jet enter, and the physical continuation has the same low polynomial terms. Thus the shift (R12) adds
$$
             \frac{r^2\omega'D}{12b^2}\mathcal U(-r,0)
$$
after division by $\delta^{k_p+3}$. Quadratic shift terms are negligible since $2k_p>k_p+3$. In (R11) the replacement of the ray by $a_0/\delta$ costs $o(1)$ after the displayed normalization by derivative convergence in (R6). The additional shift from $a_0$ is of still higher order there. Adding to (R11) and using (R10) cancels $g(r)$.

For a finite list put
$$
 F(r,\theta)=\sum_j M_j(r)D_j(\theta),\qquad
 \mathscr T F=\omega'\,(r\partial_r F-3F)-6\omega\partial_\theta F .
$$
Although the positive equation determining the root is nonlinear, both leading contributions in (R11) and (R12) add linearly. At the real root exactly
$\Im(\overline{c_b} W_+)=\Re(\overline{c_b}\xi_0)\mathcal R_+/|\xi_0|^2$.
Consequently the **actual residual response** is
$$
 \delta^{-N}\mathcal R_+(-\delta r,\theta)
          \ \longrightarrow\
   \frac{|\xi_0|^2}{\Re(\bar c\xi_0)}
                  \frac{r}{3 b^2}\,\mathscr T F(r,\theta).    \tag{R13}
$$
All estimates and limits here hold in $C^1$ on compact scaled radial intervals and the entire real circle. Indeed the integral calculations occurred on compact subsets of the independent product sectors, the angular functions have a common smaller strip for each fixed step, and the real implicit shifts have a uniformly nonzero divided derivative. One can either differentiate the implicit equations with these uniform bounds or use their local holomorphic versions with conjugated reflected arguments, on smaller disks about each point. This justifies in particular the derivative of the limit in $r$. For a density vanishing at an angle the formula reduces to the purely transverse part of (G7).

## R4. Forcing a transverse ring

Start with the $J$-even configuration of O sufficiently close to its small-center limit. By (O.4) and its differentiated bounds at fixed small $b$, $\omega$ divided by a nonzero constant is close in $C^2$ to $\sin\theta$. We keep this closeness, and the fixed first-phase inequality, by the small total costs permitted in B2. The following construction needs only this open condition and, for the even version, oddness of $\omega$.

Choose a small fixed scaled radius $r_0>0$ within the range justified in R2–R3, and write $\mathscr D=r\partial_r$. We first prescribe the three functions $F_0,F_1,F_2$ intended as the values of $F,\mathscr D F,\mathscr D^2F$ there. Let $d_0(\theta)=\sin(2\theta)$ for the even version. It has $d_0'<0$ at the zeros of $\omega'$ and $\int_{S^1}\omega' d_0=0$ by parity. For a small nonsymmetric perturbation, subtract from $\sin(2\theta)$ the scalar multiple of $\omega'$ making the integral zero. This correction is small in $C^1$ by closeness to a constant times the sine, and the strict derivative condition persists.

Take a smooth periodic primitive $F_0$ of $\omega'd_0$ and put
$$
        F_1=3F_0+6\omega d_0,\qquad
        F_2=3F_1+54\omega d_0+K\omega'.
$$
In the even version all three functions are even. Substitution gives
$$
 \begin{aligned}
       \mathscr T F|_{r_0}&=0,\\
       \mathscr D\mathscr T F|_{r_0}
         &=\omega'(F_2-3F_1)-6\omega F_1'
           =K(\omega')^2-36\omega^2 d_0' .
 \end{aligned}                                                  \tag{R14}
$$
This last expression is strictly positive everywhere for a sufficiently large fixed $K$. Indeed it is positive near the zeros of $\omega'$ by the derivative sign and the simultaneous nonvanishing of $\omega$ there, and one can dominate the bounded negative part on the remaining compact set. The $54$ in this computation comes from $F_1'=9\omega'd_0+6\omega d_0'$.

To arrange the radial data, choose $r_0$ with $\Im\chi_*(ir_0)\ne0$, possible in any small interval by G6. For profiles $P(s^2)\chi_*(s)$ with real polynomial $P$, the derivative $M'(r)$ is $2r\,\Im\chi_*(ir) P(-r^2)$. Thus the two data $\mathscr D M,\mathscr D^2 M$ at $r_0$ are independently assignable by the value and derivative of $P$ at $-r_0^2$. Among profiles with those two data zero one has $M(r_0)\ne0$. Otherwise the integral
$$
 \int_0^{r_0}2s\,\Im\chi_*(is)(r_0^2-s^2)^2 Q(-s^2)\,ds
$$
would vanish for every polynomial $Q$, contradicting polynomial density after substituting $s^2$ and the nonvanishing on a subinterval. Choose three profiles with invertible three-row data. A linear combination of their $M_j(r)$ with smooth angular coefficients therefore gives exactly the desired three functions. This is a finite number of profiles, to which the scaled radius convention at the end of the first paragraph of R3 applies.

By (R14) the right side of (R13) vanishes at $r_0$ and has strictly positive $r$ derivative there uniformly around the circle. Choose a small closed interval $[r_-,r_+]$ with $r_-<r_0<r_+$ on which the derivative is uniformly positive and with strict opposite signs at the two ends. Approximate the three smooth angular coefficients by trigonometric polynomials in $C^2$, even if required. All three strict inequalities persist. This uses approximation for constructing an open condition. The next step produces exact zeros of the actual field, not approximate zeros of its angular expansion.

For sufficiently small finite $\delta$ use these three actual pulses and the old chart correction of R2. Formula (R13) shows that on the **whole** scaled interval and circle
$$
  \mathcal R_+(-\delta r_-,\theta)<0,\qquad
  \mathcal R_+(-\delta r_+,\theta)>0,\qquad
       \partial_r\mathcal R_+(-\delta r,\theta)>0 .           \tag{R15}
$$
The derivative means differentiation of the composite with $-\delta r$. There is one and only one root in this interval for each angle. It gives a real analytic periodic function $r_*(\theta)$ by the implicit function theorem and uniqueness. The points
$$
  \big(u=-\delta r_*(\theta),\
                  a=H_-^+(-\delta r_*(\theta),\theta),\
                  \theta\big)
$$
form an embedded closed curve and both phases of the continuation vanish there. The derivative of the first projection in $a$ is nonzero, and the second projection differentiated along the first-phase surface in the radial direction is nonzero by (R15). Thus the two real gradients have rank two at every point of the ring. The factor $\sqrt{\rho/b}$ relating $W$ and $Z$ changes neither this rank at a zero nor either zero condition.

## R5. Iterating without replacing moving zeros by linearized values

Begin with B2 through $m=6$, so the actual compatibility rows through $N=10$ hold with a correction chart. After making (R1) at any step with the exact old correction, the chart through the same order is simply recentered. In additive reference coordinates its new correction for a further input $X$ is
$$
                     R_m(P_\delta+X)-R_m(P_\delta) .
$$
The base point is now the fully corrected probed geometry. All actual inputs used to preserve that step have zero direct jets through $m+3$, and the extended low-regularity chart has the same label convention as in C4. The small neighborhoods may be decreased after recentering. The finite pulse becomes part of the fixed base wall. The inverse, mixed-norm estimates and consistency of the chart persist by the choice of the small pulse. This permits the usual next step of B2 through $m+4$, which is followed by a new ring construction at that step.

All earlier inequalities (R15) refer to fixed compact intervals disjoint from the seam. They are open in the low norms used for continuation and evaluation in B3–B4. This applies to the composite derivative there as well. They can therefore be preserved through the entire infinite procedure. More explicitly, after producing an interval choose a positive radius in the common low graph, sector and field control topology on which its three inequalities have at least half the obtained positive margins. Impose on each later increment a bound smaller than this radius times $2^{-j-1}$ for the $j$th later increment. Only finitely many constraints are active at each finite step, and even the infinite limit then retains positive margins. Choose the successive probe scales so their physical intervals $\delta[r_-,r_+]$ are disjoint, decrease to zero and satisfy any prescribed positive upper bounds. The two changes at each stage have arbitrarily small costs through order $m-4$ in the mixed and complex derivative norms from B2, with any required fixed angular indices, and arbitrarily small leading-coefficient costs. Indeed the logarithm step has these properties by B2, and the bare probe is small even through radial order $m$ by (R1), with the previous correction small in every required fixed norm. In choosing the costs also impose summability in these increasing norms, as in B2.

The limit therefore has all the compatibility equations, the uniform analytic sector and angular strip, and all the strict inequalities (R15) simultaneously. Each final ring is obtained by solving the residual equation for the **limit** graph using its own strict inequalities. The curves need not stay pointwise fixed during the iteration. The first-phase root and second-phase residual have the asymptotics of B4, including flatness of the latter, despite all the strict inequalities in the shrinking bands.

Finally choose the initial neighborhood and small negative collar as in G7 so the smooth first-phase graph can be installed over every selected interval. The uniform derivative control (B7) makes the $C^1$ cost small there. All scales can be chosen within that collar. The first-phase projection can be held fixed by the strict initial margin in (O.4). Use the unchanged buried controls outside the collar to restore the complete chamber doublet and the invertible two-component pressure projection as in S6. These operations leave the readings and rings exactly unchanged. The resulting legal materials and their exterior therefore have the claimed properties.

The circle of strict second-phase sign on even one boundary of one of the chosen bands already excludes every smooth matching completion by B4. It is also possible to use a single site of that band in Theorem Q, or one on an arbitrarily smaller band if the prescribed uniform geometric priors require it. The proof produces no obstruction for an exterior for which the whole residual vanishes. In particular the transverse zeros obtained here cannot be promoted to a common physical wall.
