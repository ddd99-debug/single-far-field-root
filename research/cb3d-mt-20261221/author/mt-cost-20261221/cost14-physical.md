# The exact price on the final single-incident material

Use the regular zero in **airy-glue**, with or without (AR24), for a fixed $N\ge1$, $m\ge4N+20$ and the two exponents $\beta=1/2,1/4$ there. Keep the auxiliary choices, the final material, the closed seam, the finite observation list, the incident coefficient and all physical scales fixed. Constants in this appendix can depend on all these choices. We keep the same $d_N=\lfloor N/2\rfloor+1$, and the normalized rows and vector $r_n$ of **cost14-price**.

## 1. The physical derivative and its norms

Use the fixed final chart $X=\Xi(A,U,\theta)$ on the fluid side, including the two geometric changes of **airy-glue**. It agrees to infinite order along the seam with (AR4). Write $\mu>0$ for the smooth conjugating multiplier in the final pullback, so the field there is $Y=\mu\,\mathcal U\circ\Xi$. The multiplier has the jets of $\sqrt\rho$ from (AR5). Perturb the actual wall by a real velocity $V_{\rm wall}$ of class $C^{m,\beta}$ with all jets on the surface through order $N+1$ zero at the whole seam. No variation of the illumination is allowed. Write $\nu$ for the normal into the fluid and $q_{\rm phys}=\partial_\nu\mathcal U$ on the wall. The physical output is the variation of its $U$ derivatives through order $N$, taken on the moving wall in the transported coordinates. It may equivalently be recorded as
$$
 f_j=\partial_U^j\partial_A(e^{-i\theta}\dot Y)|_{A=U=0},
                  \qquad 0\le j\le N,                            \tag{AQ1}
$$
using both real components and a pullback whose volume velocity jets through $N+1$ vanish at the seam. The extension constant transversely near the wall works. The corrections below have such a pullback automatically. The multiplier in any changing chart is chosen to have fixed jets at the seam.

Indeed the bottom identity for a zero Dirichlet field is
$$
 \partial_A Y=\mu\,(\Xi_A\cdot\nu)\ q_{\rm phys}\circ\Xi .
$$
Its factor is positive, and its variation has zero $U$ jets through order $N$ since the varied normal uses one wall derivative. Thus (AQ1) differs from the transported pressure rows only by the fixed phase and a smooth invertible triangular transformation using lower orders. This transformation and its inverse are bounded on
$$
    \mathcal F_s=\prod_{j=0}^N (C^{s-j,\beta}(\mathbb S^1))^2
       \qquad(s\ge m).
$$
The derivative in (AQ1) can also use the Euler response $\mu\,\dot{\mathcal U}_{\rm Eul}\circ\Xi$, since the local material correction has all the required zero jets. In the fixed frequency-one coordinates of (AR4), the following estimates hold.

* The physical derivative from wall velocities to (AQ1) has a bounded linear right inverse on $\mathcal F_{m+d_N}$ with values in $C^{m,\beta}$ wall velocities of the indicated kind. One can demand in addition zero variation of the complete three spectral entries and all the prescribed finite fluid readings. Smooth targets can be realized by smooth velocities.
* For every such velocity, even without any auxiliary conditions, the normalized coefficient $\mathscr J_N(n)$ of (AQ1) satisfies
$$
    |r_n\mathscr J_N(n)|
         \le C n^{-m-\beta-d_N}\|V_{\rm wall}\|_{C^{m,\beta}}
                 \qquad(n\ \text{large}).                       \tag{AQ2}
$$
Consequently $d_N$ is the sharp loss in these norms for arbitrary rows. The same test at frequency $n$ as in §5 of **cost14-price** costs at least $c n^{d_N}$, and at most $C n^{d_N}$ with all the extra controls, when its $\mathcal F_m$ norm is bounded and its positive normalized coefficient is $n^{-m-\beta}e_{Q_q^0}$. In particular the lower bound is a statement about actual wall velocities, independent of the choice of a profile basis.

## 2. Lower estimate at the physical solution

In the fixed chart let
$$
  H=\frac{V_{\rm wall}\cdot\nu}{\Xi_A\cdot\nu},\qquad
  \widehat q=\partial_A Y|_{A=0}
             = e^{i\theta}P(U)+U^{N+1}a(U,\theta)                 \tag{AQ3}
$$
with $a$ smooth. The second identity follows from the prescribed jets, by Taylor division in $U$ at every $\theta$. The outgoing Euler response has chart datum $-H\widehat q$. This follows by differentiating the zero trace, with no incident derivative, using the fixed exterior inverse after pullback. Cut off inside the chart as in **cost14-price**. The complementary part is separated and contributes $O_L(n^{-L}\|V_{\rm wall}\|_{C^{m,\beta}})$ for each $L$, by the separated boundary kernel. All constants below are for one fixed smooth solution.

**Comparison with the thin rotational tube.** In this chart the true equation and (AR5) have smooth divergence form coefficients whose differences are flat at the seam. The first-order and mass coefficients have the same property, using the same variational density and conjugation. Apply the comparison tube solve of §3 of **cost14-price** to the *entire local datum* of (AQ3). Cut this solution off and pull it to the true fluid in the fixed chart. The commutator on the cutoff region has the separated bounds there. The new source from the coefficient differences gives arbitrarily smooth seam traces with each fixed norm bounded by $C_l\|V_{\rm wall}\|_{C^{m,\beta}}$, as follows.

Write $d_*=(A^2+U^2)^{1/2}$. The comparison solution has $H^1$ norm bounded by the displayed velocity norm by the tube inverse and a trace lifting. Decompose the difference fluxes and mass sources into dyadic annuli $d_*\asymp t$, leaving the divergence outside the partitioned flux. By flatness each such source has variational dual norm at most $C_B t^B\|V_{\rm wall}\|_{C^{m,\beta}}$ for every $B$. Its true zero-boundary inverse has that $H^1$ bound up to a fixed factor and is homogeneous on $d_*<c t$. Local rescaling and zero-trace regularity therefore bound its derivatives through any fixed order $l$ on the seam by $C_{B,l}t^{B-l-3/2}\|V_{\rm wall}\|_{C^{m,\beta}}$. Sum with $B>l+2$. To identify the traces, first take smooth data. Then omitted tails of the flat products tend to zero also in every fixed smooth norm for these data, by the same flatness with differentiated partitions, so ordinary regularity identifies the sum. For finite regularity approximate the data in $C^{m-1}$ by smooth data. The summation bounds actually use only the trace lifting norm, and ordinary boundary estimates identify the limiting derivatives through $N+1$. This proves the asserted smooth angular estimates for those traces, including high tangential derivatives by convergence. Thus the error, including any additional sign mixing of the two angular frequencies, contributes $O_L(n^{-L}\|V_{\rm wall}\|_{C^{m,\beta}})$ for arbitrary fixed $L$ in the normalized rows.

**The finite pressure defect.** The first part of (AQ3) in the tube is exactly the comparison estimate (AP6). In applying it we may take $K_N=N+8<m$. In fact before the final normal differentiation the amplitudes in (AR7) have ordinary degree at most zero in the count of (AP4), including after slow differentiation. Application of the differential equation adds at most two powers of $1+|\xi|$, and the residual derivatives through order $N+2$ add at most $N+2$. The integrated bound in §4 of **cost14-price** follows with $K_N=N+8$, also covering all moment orders in (AP4). The cutoff transition argument differentiates symbol kernels, with no additional derivatives on the input needed.

For the second part of (AQ3), the two shifted modes in the tube use, respectively, the Fourier coefficients at $n$ of $e^{-i\theta}aH$ and $e^{i\theta}\overline a H$, absorbing the strip cutoff. Denote either of these coefficients by $b(U)$. For $0\le j\le K_N$,
$$
     |\partial_t^j b(t/n)|\le
             C n^{-m-\beta}\|V_{\rm wall}\|_{C^{m,\beta}}
             =: E_n .
$$
Here the $n^{-j}$ from rescaling compensates for the $j$ fewer angular derivatives, as after (AP6). Up to sign its boundary datum before applying the scaled normal multiplier is
$$
           h\,[n^{-N}t^{N+1} b(t/n)],\qquad t=U/h.
$$
Every moment of the bracketed function occurring through the truncation, **in either phase separately**, is bounded by $C n^{-N}E_n$. Indeed on bounded intervals use the $K_N$ derivatives and (AP4)'s ordinary degree bound. On the complement use the rapidly decreasing inverse symbol kernels against the polynomial growth $|t|^{N+1}$. This also allows all local polynomial terms. For the remainder, the $L^1$ norms of the derivatives through $K_N$ of the bracketed function are at most $C n^2 E_n$ since $|t|\le u_0 n$. The residual argument of §4 of **cost14-price** thus gives $O(h^{J-N-4}E_n)$ in the normalized rows. The vector $r_n$ is bounded, and $N\ge d_N$. Hence this defect satisfies (AQ2) without needing any of the Airy cancellations. This proves the full lower estimate. For $N=1,2$ the defect estimate uses equality in $N\ge d_N$ and we make no claim of a smaller error there.

## 3. Upper estimate with all physical linear equations

This step uses the augmented **regular** zero, not a presumed surjectivity at an arbitrary geometry. Work at the final fixed zero of the smoothed (AR20). Quantities $R_\varepsilon,K_{\varepsilon,H}$ below refer to **airy-glue**. In this section $H$ denotes the already solved (AR13) displacement, which is smooth and flat to all orders on the seam. The term (AR24), when present, stays fixed. Put
$$
                 \Lambda W=R_\varepsilon K_{\varepsilon,H} W
$$
for local tube fields $W$, retaining the global response at the separated fluid observations as well. Let $f\in\mathcal F_{m+d_N}$ be the desired rows and set $W=\mathcal D f$, using the lifting after (AR18). Then $\mathcal J W=f$, $W\in\mathcal Y$, and
$$
 \|W\|_{\mathcal Y}+\|\mathcal C f\|_{\mathcal B}
      \le C \|f\|_{\mathcal F_{m+d_N}} .
$$
Here $\mathcal Y$ carries the same ordinary norm and (AR15) weights as the local space in **airy-return**. The second bound is (AR19). We do not assume that $W$ itself lies in $C^{m+N+1,\beta}$.

The field $\Lambda W$ is bounded in $\mathcal Y$ and has $\mathcal C\mathcal J\Lambda W$ bounded in $\mathcal B$ by the same right side, with bounded separated readings. To see this, the coefficients of $K_{\varepsilon,H}$ are now smooth and flat to arbitrary order, since the already solved $H$ has this property. Their support is interior to the working tube except at the true bottom. Multiplying them by $W,\nabla W$ gives precisely the improved flux and mass bounds used for (AR17). Indeed the weighted derivatives through $m+N+3$ of $W$ grow at worst by the fixed inverse powers from (AR15) on the scaled balls, and the coefficients absorb all these powers. This gives $C^{m+N+1,\beta}$ for $\Lambda W$ and the weighted estimates by the rescaled proof there, using the smooth inverse of (AR23). In particular (AR19) applies. The required jets of the strong equation vanish because its source is flat through those orders and the operator jets are unchanged.

Use the unknowns $(\dot v_*,\dot B,\dot z)$ of the augmented derivative, where $\dot z$ denotes all finite controls. Write $Z$ for the derivative of the right-hand side of the smoothed (AR16) in these unknowns, **before** adding the lift. In the original linearized problem replace $Z$ by
$$
                         Z_{\rm tot}=Z+\Lambda W.                  \tag{AQ4}
$$
Impose
$$
  \dot v_*-(I-\mathcal D\mathcal J)Z_{\rm tot}=0,\qquad
  \mathcal C\mathcal J Z_{\rm tot}=\mathcal C f .
$$
Require zero variation of the spectral matrix, the fluid readings evaluated using (AQ4), and the finite normalizations. This is the original augmented derivative with a known right side. Indeed the lift changes neither geometry nor spectrum directly and affects the fluid readings only by its separated response. All right sides have just been bounded. The isomorphism retained in **airy-glue** therefore gives a solution depending linearly and boundedly on $f$ on the stated scales.

Injectivity of $\mathcal C$ gives $\mathcal J Z_{\rm tot}=f$ and hence $Z_{\rm tot}=\dot v_*+W$ on the tube. In differentiating the physical fixed-point equation for the total field, every geometric derivative in $Z$ was taken at the actual field. The only term using the trial field derivative is $\Lambda\dot v_*$. Formula (AQ4) changes this into $\Lambda Z_{\rm tot}$ since $K_{\varepsilon,H}$ is supported in the tube. Thus (AQ4) solves exactly the linearized physical equation for the velocity $(\dot B,\dot z)$, by uniqueness of the pulled-back outgoing problem. The lifting introduces no incident or volume source in that equation. The finite fluid conditions and the matrix conditions therefore refer to the physical derivatives. The wall velocity is bounded in $C^{m,\beta}$ by (AR14) and (AR22), with the required zero seam jets, since finite geometric controls prior to smoothing have separated support. This proves the upper estimate.

For smooth $f$, the solutions on the two scales coincide by uniqueness on the weaker scale. Translate the linearized problem as in §3 of **airy-glue**. The base solution translates smoothly in the weaker space there. The additional right sides also translate smoothly, because $\mathcal D$ is equivariant, $f$ is smooth, and the base displacement and all its translated derivatives are smooth and flat along the seam in the estimates for $\Lambda W$. The translated inverses are smooth by the isomorphism and the conjugated operator estimates there. Consequently $\dot B$ has all angular derivatives, and the resulting wall velocity is smooth by (AR14),(AR22). This proves the smooth assertion.

The result measures how costly arbitrary *linearized* rows are at one material designed for each finite $N$. In particular no bounded derivative loss independent of $N$ can suffice for these right inverses. This gives no lower estimate for specific nonlinear correction targets, no uniform bounds in $N$ for the materials or inverses, and no decision about infinite-order matching. Fixed scaling and rotation to any prescribed wave number and incident direction only change the constants and the fixed triangular conversion of the rows.
