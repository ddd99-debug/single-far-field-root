# Three distinct responses on the first annulus

## KC1. The remaining scales

Use KB. To resolve the first, second and third losses it suffices to retain **only** the actual Eulerian first derivative from (KB.2) at the initial actual room, including the fixed coefficient $L$. We will need errors $o(L\delta^{5/2})$ in the two full exposed traces and $o(L\delta^{1/2})$ in the chamber conormal, all in $L^2$ with the same parameter derivative convention.

We first explain this reduction. The Robin form of the question has the same scaled inverse estimate as HE1, with the exterior block replaced by the boundary term of $C$ of (5). In the homogeneous contradiction proof the strictly positive imaginary part forces the trace to zero; the layer, reservoir and conormal arguments are unchanged. The shifted energy estimate follows from the form and trace bound. Alternatively this is the bounded inverse of AF4 with $L=-C$ there. Thus the Robin fields $R_i$ with data $g_i$ on the starting room satisfy, after comparison with the chosen modes, the analogue of (HG.1). The trial modes have no trace and equation error just $N-g$, so that their difference from $R_i$ is smaller than any required power in the scaled norm. The same holds for the physical correction in (HG.1). The weighted coordinate derivatives on the annulus of the chamber modes, the two Robin fields in the original order, and the single-material total field as a pair therefore have a common approximation on that annulus,
$$
 \partial_q(\sqrt{R_c}\,\text{field})
                    =-2s T_b^{-1}c+O(C_* s^3).                  \tag{KC.1}
$$
For the Robin fields the error can be complex. The assertion follows from the actual comparison to $w$ and the true exterior jets in HG1, smooth Dirichlet estimates at distance comparable to $\delta$ from the seam, and the absence of degree three. It holds through any fixed number of scaled derivatives used below. The starting traces and pressure discrepancy can be required smaller than every selected power of $\delta$.

For the carrier linear term use JD2. Its WKB extensions miss the exposed face, with arbitrarily small residual. The same construction works in the Robin equation since it uses only the Dirichlet arm. The retuning derivative is the same spectrally determined one. For the other controls excluding (KB.2), their first-order norms give bounds $C_*\epsilon\delta^{-25}$ for the mean and ordinary terms or smaller for the disks. At the level of these measurements the quadratic carrier terms can simply be bounded by $C_*\epsilon\delta^{-36}$ times harmless fixed additional powers. To be precise, for trace estimates the analytic form bounds use just the first-order norm in JF3, with trace constants on fixed collars and their polynomial costs. For the chamber conormal use one further local estimate on the exposed face. The changes supported at transverse scale $\delta$ can be extended at distance at least $c\delta$ from the exposed face, including the rim. Hence a whole $\delta$-sized neighborhood of that face is unchanged on the first annular solve. On smooth face patches of radius comparable to $\delta$ and on a quadrant collar of radius comparable to $\delta$ at the rim, the $H^2$ estimates for a homogeneous DD solution control its conormal by at most $C_*\delta^{-3}$ times its local energy on enlarged patches. This follows by scaling the smooth estimates and the right-angle estimate of G2, using Poincaré at the zero trace and the trace theorem. Use a bounded-overlap cover. The baseline normalized frame has bounded local energy near $V_a$; on remote patches for this derivative estimate apply it to the **increment**, whose global energy bound is (U.10) and (AF.6). Thus even a cost of three extra powers is sufficient. The same argument handles the residual of the carrier extensions on those patches by including the small source. All these bounds are $o(L\delta^{5/2})$ by (KB.1), as are the nonlinear tails involving the additional null profiles by $m\ge512$. Later scales were selected to be negligible by KB1. This proves the reduction.

## KC2. Flat profiles

In this chapter use the physical fields without the comparison matrix, weighted by $\sqrt{R_c}$ near the rim. Write
$$
         C_0(\theta)=2T_b^{-1}c/c_1,\qquad
              d(t,\theta)=t\varphi(t,\theta;x).
$$
By (KC.1) and $G=c_1+O(s^2)$, on the buried face the weighted Eulerian first boundary values from (KB.2) are
$$
                 L\delta\, C_0 d(s/\delta,\theta)
                                      +O(C_* L\delta^3).         \tag{KC.2}
$$
The actual three spectral compensation derivatives have negligible effects by (KB.3) and the Hadamard formula of U7. We keep the scaled angular dependence in $d$ and omit it temporarily in the transverse profiles.

Use coordinates $t=P/\delta$, $v=Q/\delta$ in the straightened $(P,Q)$ chart of HE2. Define $U_D,U_N$ as the Poisson extensions in $v>0$ of the odd and even extensions, respectively, of $d$ from $t>0$ to the whole boundary. The full physical half-plane profile $U_H$ uses extension by zero on the other side; thus $U_H=(U_D+U_N)/2$. Restricted to the quadrant, $U_D$ is Dirichlet and $U_N$ Neumann on $t=0$. Put
$$
  h(v)=U_N(0,v)=\frac2\pi\int_0^\infty
                        \frac{v}{t^2+v^2}d(t)\,dt,\qquad
  b_D(v)=-\partial_t U_D(0,v).
$$
The canceling moments (KB.3) give rapid fixed-order decay at infinity of these profiles and their derivatives. For example through degree 20 all polynomial moments of the boundary data vanish, and expanding the Poisson kernel outside twice the support gives decay at least $O((1+r)^{-20})$ with scaled derivatives there, $r^2=t^2+v^2$. The profiles are smooth up to the origin since the data vanish near it.

We need
$$
              \int_0^\infty v^\alpha h(v)\,dv=0
                   \qquad(\alpha=\alpha_p,\ 1).                 \tag{KC.3}
$$
Subtract $1/v$ from $v/(t^2+v^2)$ using the zero integral of $d$. For $0<\alpha<2$ the remaining scalar integral is a finite constant times $t^\alpha$ by scaling, and absolute integrability justifies the order exchange. This proves (KC.3) by the moments of $d$. Define a further real harmonic profile
$$
 B(t,v)=\frac{1}{2\pi}\int_0^\infty
          \log\frac{t^2+(v+w)^2}{t^2+(v-w)^2}\, h(w)\,dw .
$$
It has Dirichlet value zero on $v=0$ and outward Neumann data $h$ on $t=0$, as follows by differentiating with respect to $t$ and using the Poisson formula on the odd extension. It is smooth up to the sides and the vertex by odd reflection in $v$ and smoothness of the odd extension of $h$. At infinity $B=O((1+r)^{-3})$ with scaled derivatives. Indeed on $w<r/2$ expand the logarithm to second order, leaving the linear term bounded by the omitted tail of the zero first moment, and integrate the cubic remainder. On the rest the rapid decay controls the locally integrable logarithm uniformly by scaling. Derivative estimates follow on rescaled annuli by local boundary estimates with the rapidly decaying Neumann data. In particular
$$
                \int_0^\infty h B(0,v)\,dv=
                            \int_{\rm quadrant}|\nabla B|^2 .     \tag{KC.4}
$$
All estimates here hold also with the finitely many angular derivatives needed below.

## KC3. The first correction of the Robin trace

In the chart of KC2 use the following approximate weighted fields, cut off at a small fraction of the observation radius $a$ within the starting collar:
$$
 \begin{array}{ll}
 \text{frame}& L\delta C_0 U_D,\\
 \text{physical variation}& L\delta C_0 U_H,\\
 \text{two Robin variations}&
       L\delta C_0\{U_N+\delta(\beta-i b) B\},\qquad
                         \beta=1/(2\sqrt2).
 \end{array}                                                       \tag{KC.5}
$$
Here $b$ is the physical seam radius. In the physical variation combine the two real entries as the real and imaginary parts of a single field. In the Robin variations the displayed formula gives two complex solutions. We justify both the sign and the required accuracy.

In the weighted equation the unflattened transverse operator is exactly Euclidean, and the remaining angular and zeroth order terms act with bounded coefficients. Straightening the graph changes the transverse principal coefficients by $O(r_0^2)$, with first derivatives $O(r_0)$ where $r_0^2=P^2+Q^2$ in the original scaled coordinates. This follows from the cubic start of $h$ in the chart in HE2. Off-diagonal angular terms have at least this order of vanishing. At $P=0$ the two leading parts of the Robin boundary operator on the weighted field $U$ are
$$
                       -\partial_P U+(i b-\beta)U .
$$
Indeed the physical outward normal points in the $-p$ direction, and $\partial_{-p}\log\sqrt{R_c}=1/(2\sqrt2)$ at zero. Differentiating the inverse weight gives the negative sign, and physical length scales multiply the local $i$ by $b$. The actual correction to this expression is $O(Q^2)$ times the first derivatives and $O(Q)$ times the value, in addition to the finite-rank part of (5), with fixed smooth measure and weight conversions. The derivative $-\partial_P$ on the added term in (KC.5) cancels the contribution of $(i b-\beta)$ on the leading term by the Neumann identity of KC2.

Here are norm details for the approximation. Work before extraction in the original scaled coordinates, where fixed powers of $b$ are harmless. The error in (KC.2) lifts to energy $O(C_* L\delta^3)$ on an enlarged annulus missing the opposite face, by transverse scaling. For the chamber comparison one can take a smooth lift with volume residual $O(C_* L\delta^2)$ in $L^2$ since two transverse derivatives cost $\delta^{-2}$ and the square-root volume is $O(\delta)$. The profiles in (KC.5) have interior equation residual at most $C_*L\delta^{8/3}$ in $L^{6/5}$ and $C_* L\delta^2$ in $L^2$. Indeed for the uncut leading profiles each twice differentiated transverse term multiplied by $O(r_0^2)$, or once differentiated term multiplied by $O(r_0)$, costs $L\delta$ times a rapidly decaying function of $(t,v)$. The same estimate holds for the lower operator and mixed derivatives. For the additional profile the corresponding size is $L\delta^2$ times $O((1+r)^{-3})$. The volume carries the factor $\delta^2$. Errors on the fixed outer cutoff cost at most $C_*L\delta^5$ by KC2, allowing inverse powers of $a$ in $C_*$. Equivalently one can use the pulled differential expressions with their smooth, uniformly positive densities.

For the local Robin error the $O(Q^2)$ derivative, the $O(Q)$ value and the local impedance on the additional profile cost at most $C_*L\delta^{11/4}$ in $L^{4/3}$ by the same scaling on the face. The finite-rank terms cost $O(C_*L\delta^3)$ in $L^2$. To see this, $g_i=O(Q)$ at the rim. Pairing $g_i$ with the trace has this bound by the one-dimensional integral. The distance from the rim is $bQ+O(Q^2)$ and the area form is $b^2 R_c(1+O(Q^4))\,dQ\,d\theta$ on this face. Thus for $\chi s^{\alpha_p}$ the possible order $L\delta^{2+\alpha_p}$ against the leading profile is zero by (KC.3). Errors in the weights cost an extra power. The integral against $B$ is bounded using $v^{\alpha_p}(1+v)^{-3}$ at infinity. This proves the asserted bound for both parts of every rank-two term, including the physical weight conversions. The impedance itself does not move.

The dual energy cost of the residuals is at most $C_*L\delta^{8/3}$ by the volume $L^6$ and surface $L^4$ bounds for energy tests. For the scaled physical and Robin inverses, local energy of the modal tests is bounded on the collar used here, and their full exposed trace is zero. The local embedding constants may use fixed powers of $1/a$. The physical first variation is homogeneous at infinity and hence uses the scaled inverse directly. For the frame use the bordered inverse with zero moments; the profiles and the lift miss the reservoir. The compensation terms were bounded after (KC.2). For its conormal the local $H^2$ estimate on the collar with its $L^2$ residual gives an error $O(C_*L\delta^2)$; away from the collar use ordinary homogeneous estimates on the fixed open patches with the energy bound. This includes the exposed overlap with losses at most powers of $1/a$. Thus (KC.5) has error $o(L\delta^{5/2})$ in the full two traces and $o(L\delta^{1/2})$ in the full conormal. All fixed polynomial costs can be absorbed as in KB1, for instance by $C_*\le\delta^{-1/1000}$ after increasing the fixed starting exponent.

## KC4. Three limiting quadratic forms

Set
$$
 \begin{split}
 Q_1(x)&=\int |C_0|^2 b_D(v,\theta)^2\,dv\,d\theta,\\
 Q_3(x)&=\int |C_0|^2 h(v,\theta)^2\,dv\,d\theta,\\
 Q_4(x)&=\int |C_0|^2 h(v,\theta) B(0,v,\theta)\,dv\,d\theta .
 \end{split}
$$
Use $v>0$ and one full angular period. Then
$$
       \frac{\Psi}{L^2\delta}\ \longrightarrow Q_1,\qquad
       \frac{4X_3}{b^2 L^2\delta^3}\ \longrightarrow Q_3,\qquad
       \frac{\Phi-4 X_3}{2\beta b^2 L^2\delta^4}\
                                       \longrightarrow Q_4.      \tag{KC.6}
$$
For the first assertion the pressure derivative in (KC.5) has leading value $L C_0 b_D/(b\sqrt{R_c})$. Metric errors are relatively small by the displayed chart bounds. The normalized discrepancy at scale $L\sqrt\delta$ concentrates at the rim, hence converges weakly to zero in full $L^2$ by the profile estimates. The Gram matrices of the measured columns converge to that of $g$, positive definite by the two leading directions. In the minimum defining $\Psi$, projection of this normalized discrepancy onto those two columns therefore has norm tending to zero. This proves the first assertion including basis optimization.

In the trace norms the physical factor $1/R_c$ cancels the factor $R_c$ in the measure, leaving the $O(Q^4)$ area correction. In $\Phi$ the finite-rank part of the imaginary impedance is negligible by the estimates of KC3 and the trace error, by Cauchy–Schwarz against the leading $O(L\delta^{3/2})$ trace. The leading term uses $U_H(0,v)=h(v)/2$. In the next difference the real part of $\beta-ib$ is $\beta$, so the cross term in the Robin norm is precisely the last term of (KC.6) in its stated units. The $o(L\delta^{5/2})$ trace accuracy is needed here. This proves all three limits. They hold smoothly on compact parameter sets: the linear profiles, the error estimates on the real and imaginary components complexified separately in KB1, and the bounded Gram inverse give the same estimates after any fixed finite number of differentiations on smaller sets.
