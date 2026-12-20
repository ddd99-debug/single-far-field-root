# A two-body pressure obstruction without mirror or rotational symmetry

HM author proof. This extension of [mirror-opening.md](mirror-opening.md) removes the relation $B=MA$ itself. It uses comparison on two physical domains whose plane traces are identified **only on the unbounded common fluid**. On the remaining part of the plane the outgoing calculation includes a double layer as well as a single layer.

## 1. Statement

Fix the original $k>0$, unit direction and coefficient-one plane. Let $t$ be a coordinate in any direction perpendicular to the incident direction and write $u$ for the other coordinates, so that $p=e^{ikd'\cdot u}$. Use two legal materials $A_+,A_-$ of the original CB problem with respective true totals $U_+,U_-$. Write $E$ for the unbounded common fluid.

Suppose $D$ is a nonempty bounded smooth planar open set, possibly with several components or holes, with closure in a disk of radius $R$. For each sign let $g_\pm$ be smooth on $\overline D$, zero at $\partial D$, extended by zero outside. We assume the following three conditions.

* The graph $t=g_\pm(u)$ on $\overline D$ is part of the respective true Dirichlet wall smooth through each rim.
* The domain $\mathcal L_+=\{t>g_+(u)\}$ lies in the own exterior of $A_+$, and $\mathcal L_-=\{t<g_-(u)\}$ lies in the own exterior of $A_-$.
* The plane $t=0$, $u\notin\overline D$ lies in $E$.

Then for an absolute $c_0>0$, if $kR<c_0$ the full complex far fields of $A_+$ and $A_-$ **must differ**. In particular the two graphs can carry different hidden walls and have arbitrary heights, signs and slopes. We assume no symmetry or congruence of the bodies or of these inner graphs. The assumption on the whole complementary plane is needed because a boundary value there has to come from $E$. No bound on the size of the rest of either material follows from the narrow common footprint.

We prove the claim by giving the precise changes to (V1)–(V22) of [the opening proof](mirror-opening.md). Its comparison, multiplier and integral estimates are proved there. No existence of a pair with equal data is assumed except for contradiction.

## 2. The comparison on two separate domains

Assume equality of the far fields. The fixed plane cancels in the difference of the two totals. By Rellich and continuation $U_+=U_-$ on $E$. Translate and scale as before, with $k=1$, $p=e^{id'\cdot u}$ in the new coordinates, $\epsilon=2kR$ using the original product, $r=|u|$ and $L=\log(1/\epsilon)$. On $r=\epsilon$ take $a$ equal to the trace of $U_+$ for $t>0$ and of $U_-$ for $t<0$. The values and all derivatives agree at zero by equality on an open neighborhood of each point of this plane circle. Use a single modified solution $W$ for this trace on the entire exterior cylinder. In (V2) let $b$ be the corresponding normalized derivative jump, using $U_+$ or $U_-$ according to the side of zero. Retain $B=1+\|b\|_\infty$, $P$, $\lambda$ and $\mathcal H$. Neither the side functions nor the modified field are assumed even in $t$.

On $\mathcal L_\pm$ use the pair $V_\pm$ given by $U_\pm$ inside the cylinder and $W$ outside. In the comparison problem the only identification of traces between the two domains is at
\[
                    \mathcal S=\{t=0,\ u\notin\overline D\}.
\]
Use the product of the two $H^1$ spaces, with matching traces there and zero graph traces for homogeneous tests. This is a closed subspace by the trace theorem on the Lipschitz graphs. Coincident spatial points of the two domains elsewhere have independent values. Where the original pair meets $\mathcal S$, the normal derivatives with the respective exterior normals sum to zero by actual equality in $E$. The common $W$ has the same cancellation. Thus the pair satisfies the comparison equation with side jump $(\lambda/\epsilon)b$ and no load on $\mathcal S$. There are no line loads at the rims. For the physical fields the weak formulation follows by ordinary integration by parts on the two domains and first-order smoothness to each true wall.

The horizontal slice estimate and coercivity of §2 of the opening proof apply to each domain separately. In testing for comparison take the two negative parts with the same spatial cut-offs. The traces still match on $\mathcal S$, so the comparison proof applies to the pair without requiring a Neumann condition on either individual field. For example construct the reference pair $V_{1,\pm}$ with normalized jump one by subtracting $(P,P)$ and lifting the compact graph data by the same compact cut-off times $P$ on each domain. This respects the matching traces. The free comparison solution $F_b$ still lives on all of space. We get
\[
             0\le V_{1,\pm}\le P,\qquad
          |V_\pm|\le B V_{1,\pm},\qquad |F_b|\le B P.              \tag{X1}
\]
At the true graph the comparison bounds the inward-fluid derivative of each physical solution by the positive reference derivative times $B$.

## 3. The jump in the central disk is not removed

Define a piecewise field $\widetilde U$ on all of space using $U_+$ in $t>0$ on its prescribed side and $U_-$ in $t<0$ on its prescribed side. In each half extend by zero through the corresponding graph into the removed part. Use the same construction for $\widetilde V$. These are computational extensions only. They can be discontinuous at $t=0$. Let $U^0_\pm$ and $U_\pm^1$ be the values and derivatives in the **same** $t$ direction on the plane from the chosen halves of the zero extensions. Put
\[
        J_0^*=U^0_+-U^0_-,\qquad J_1^*=U^1_+-U^1_- .
\]
Both are supported over $\overline D$. In the notation of (V4), with $S_{\rm wall}$ the sum of the two pressure measures in the **open** halves,
\[
  \begin{split}
       S&=(\Delta+1)\widetilde U
          =S_{\rm wall}+J_1^*\delta_0(t)+J_0^*\delta'_0(t),\\
       \widetilde U&=p-\Phi_+*S,\\
       \mathcal H\widetilde V&=(\lambda/\epsilon)b\,dS_{r=\epsilon}-S.
                                                                    \tag{X2}
  \end{split}
\]

The signs follow by differentiating the two pieces across $t=0$ in the distributional convention. One-sided derivatives at plane contacts have the same meaning as in the proof of (V4), now taken separately. All wall measures and plane terms are compactly supported inside $r\le\epsilon/2$. The first extension has the actual outgoing end since both totals agree outside a large ball. The second extension has the **same two plane jumps**, and the sign of the $\mathcal H$ principal part is minus the Laplacian. This proves (X2), including the potential formula by entire outgoing uniqueness.

At the central disk it no longer makes sense to use a global $H^1$ estimate for $\widetilde V$. Instead the original cut-off comparison test giving (V6) applies to $V_+,V_-$ together, because the only common seam is $\mathcal S$ and its loads cancel. Hence the sum of the two **one-sided** $H^1$ norms of $\widetilde V$ in $|t|\le5$ is at most $C B/\sqrt L$. The trace jump in the disk satisfies $|J_0^*|\le4B$ by (X1). In pairing $\mathcal H\widetilde V$ against a smooth compact test $F$ in this strip, use the two one-sided energy pairings and add
\[
                  \int_D J_0^*(u)\,\partial_t F(0,u)\,du .         \tag{X3}
\]
This is exactly the contribution of the singular part of the first derivative of $\widetilde V$. There is no assumption that the physical plane derivative jump is small.

Since (V7) is smooth through the whole separated source cylinder, (V8) holds with the compact distribution $S$ of (X2), acting also by its derivative on the kernel. For precision, $\Phi_-*S$ on the exterior cylinder still decays with finite energy, by separation and the compact supports of both layers. All operations in the proof of (V7) are legitimate with one additional axial derivative. An adequate uniform estimate to bound (X3) is
\[
         \sup_{|u|\le3\epsilon/4,\ s,\phi}
                            |\partial_s K(s,\phi,u)|\le C/\epsilon .
                                                                    \tag{X4}
\]

Indeed (V9a) gives $H^2(ds)$ norm at most $C_N(1+m)^{-N}\epsilon^{-1/2}$ for $Q_m$. One more derivative costs an additional $\epsilon^{-1}$ by the same argument, since the third derivative singularity is $O(\rho^{-2})$, $\rho\ge\sqrt{s^2+\epsilon^2/16}$, stable under fixed angular differentiations. Therefore the multiplier bound $CL(1+m+\epsilon|\xi|)$ gives $H^1(ds)$ norm at most $C_N(1+m)^{1-N}L\epsilon^{-1/2}$ for the differentiated multiplier output. Sum and embed. The directly differentiated radial term costs $C L$ by the second derivative bound, giving (X4).

In the test immediately following (V9) take $F=(1-\eta(s))\chi(u/\epsilon)K(t-s,\phi,u)$ as there. The last integral (X3) costs at most $C B\epsilon$ by (X4) and the area of $D$. The rest is bounded by $C B/\sqrt L$ using the one-sided energy estimates and (V9). This proves the same uniform central error as before. Away from zero the strip pressure bound (V5) follows from (X1) on the two separate true walls in their assigned halves. We obtain (V10) for the generally **nonsymmetric** measure $\sigma$ from (X2) outside the central cut-off.

## 4. Comparison across the artificial side and propagation

After the cut at zero the removed sets inside $r\le\epsilon$ are
\[
 \begin{array}{ll}
             0<t\le(g_+(u))_+ &\text{in the positive half},\\
             0<-t\le(-g_-(u))_+ &\text{in the negative half}.
 \end{array}
\]
For $V_*$ adjoin the whole comparison screen $t=0,r\le\epsilon$ to their union. Use the same coercive variational definition in §4 of the opening proof. The comparison operator uses the **single full-space** equation here, and $V_*$ need not be even. The positivity $0\le V_*\le P$ still holds.

For (V11), compare on the two cut halves **together**, with zero trace imposed for the tests at $t=0,r\le\epsilon$ and equal traces across $t=0,r>\epsilon$. The two reference solutions $V_{1,\pm}$ have nonnegative traces on their interior cuts, agreeing with one another on the exterior part, with cancellation of the seam derivatives there. The full-space $V_*$ has zero trace on the interior cuts and no jump on the exterior part. Therefore $V_{1,\pm}\ge V_*$ on their respective halves, with zero extensions as before. Likewise $|F_b-\widetilde V|\le 2B Y$, using $Y=P-V_*$, the bound on the artificial cut and comparison on the two parts with the exterior seam identified. In particular we do not assume that $F_b-\widetilde V$ is an energy function across the interior cut.

All tests in (V13)–(V16) are separated from $t=0$. There the graph of each sign for the true field agrees with the corresponding wall of the positive comparison field. The Wronskian gives (V16) for $S$ with the indicated two supports. The function $n(t)=\int Y(t,u)\,du$ is nonnegative, bounded by $C/L$, and integrable for each candidate by the cut-off argument of §9 of the opening proof using (V13).

Evenness of the auxiliary obstacle is unavailable, so we use the finite-shift argument (V21), with the axial shifts $\pi,\pi/2$. On the positive ray the removed sections decrease by inclusion, and on the negative ray they increase. Apply the proof there on these two intervals separately, interchanging which signed part is taken for the opposite order. The strip crossing the origin costs $C/L$ by the size bounds of $n,n_\gamma$. This gives (V21) with a fixed absolute constant on the right times $1/L$. No axial monotonicity or evenness of the density itself is needed. In the backward amplitude equation use the reflected coefficient $n(-s)$ when reducing by change of variables to a forward equation. It has the same estimates.

Consequently (V22), (V17) and the positive resolvents (V18) give $\|u_\pm\|_\infty\le C B/\sqrt L$ and
\[
                     \|b-1\|_\infty\le C B/\sqrt L.
\]
The constants are independent of both depths and of the actual plane jumps. Taking $L$ sufficiently large gives $\Re b\ge1/2$. The pair comparison proves $\Re V_\pm\ge0$ in their respective working domains.

## 5. The actual two-body contradiction

At a point $u_0$ of $\partial D$, the two physical fields and their first derivatives up to their own smooth walls have common limits by approaching through $\mathcal S$ in $E$. Their common value is zero. We claim that their common **horizontal** gradient is zero.

In fact the two local graphs continue smoothly through the rim by the implicit function theorem. On the immediately exterior side in the plane, the continuation of $g_+$ cannot be positive because the entire half-line $t>0$ there lies in the own exterior of $A_+$. Similarly $g_-$ cannot be negative there. Thus
\[
            \partial_{\nu_D}g_+\le0,\qquad
            \partial_{\nu_D}g_-\ge0\quad\text{at }u_0 ,
\]
with the planar outward normal $\nu_D$. Both tangential derivatives vanish. The two differentiated zero graph traces now give for the common gradient
\[
               \nabla_u U=-\partial_t U\,\nabla g_+
                          =-\partial_t U\,\nabla g_- .
\]
If the slopes are distinct this forces the full gradient to be zero. If they are equal then both graph gradients vanish, giving the claim as well.

Take a small horizontal disk in the complement of $\overline D$ tangent at $u_0$ and inside the artificial cylinder. The three-dimensional ball with this disk as equatorial section lies above and below the open complementary plane. Patch the real fields of $A_+$ on its positive half and $A_-$ on its negative half. The fields agree in a neighborhood of each interior plane point by equality in $E$, so this gives one real Helmholtz solution in the open ball.

It is nonnegative by the last comparison, strictly positive by the strong minimum principle and continuation of either physical real solution to its end with $\Re p=1$ on the vertical axis. It is zero at the tangency point. Hopf's lemma for this positive superharmonic function gives a strictly positive inward horizontal derivative, in contradiction to the common horizontal gradient just proved zero. This completes the exclusion.

The same proof permits the chamber changes of §8 of the opening proof separately on each side, provided the combined working domains meet its true wall, aperture and chamber hypotheses, and are now joined for comparison on $\mathcal S$ in place of the two exterior Neumann conditions. One uses the logarithmic cut-off of that section on **both** domains in the proof of the one-sided version of (V6). The actual rims still require the stated local graph and half-line geometry for the final horizontal derivative test. For the section-order variants of §9 both rays must be counted in (V21). Their signs of ordering can differ.

For finite examples of the graph theorem take a lower graph and completion as in §7 of [mirror-cylinder.md](mirror-cylinder.md) at any sufficiently small radius, together with its reflection, and vary the positive hidden graphs of the two bodies **independently** by small smooth cut-offs over the central disk. One can keep the annular overlap and external faces unchanged, with no equality or identification of the own fields over the remaining central gap. The two projections, plane outside the common rim, through-rim smoothness and single-sidedness persist, and the open material and own exterior are still connected by the vertical interval construction. The theorem holds also for unrestricted choices of the other walls satisfying its hypotheses.

This gives no general identification of two independent hidden fields. It is a restricted two-body exclusion obtained by carrying both central jumps through the exact outgoing calculation. In particular nothing here lets one take a derivative across an arbitrary hidden plane as if it were visible, change the coefficient of the measured incidence, or conclude general three-dimensional uniqueness.

