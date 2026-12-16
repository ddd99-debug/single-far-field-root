# NCC48-03. Approximate primitives and genuine derivative cancellation at a first unpriced step

In the setting of NCC48-02 suppose there is a first unpriced step on a finite directed marked-start path. The previous steps are all priced. Denote the earlier lows by $a_0=a,\ldots,a_{b}=u$, the terminal argument after the step by $c$, and the ordinary mark at $a$ by $A$. Use NPR47-04 (1) with
\[
           P\,dc-p\,dA=\sum_{i=0}^b C_i\,da_i,\qquad
           T=(-p^2/p^1,1),\qquad T p=0.                             \tag{1}
\]
All these variables are on the actual moving germs. Use a regular first mark pivot and the usual choice of countable tests. The following restrictions hold almost surely. No simple critical point hypothesis is needed.

1. At order $m=1$, at least two coefficients $T C_i$ are nonzero as germs.
2. At $m=2$, use $T\sum C_i da_i=0$ to shorten the scalar form
   $\sum (C_i^1/p^1)\,da_i$. It cannot be reduced to a single nonzero regular multiple of one $da_i$.
3. At $m=4$, $\sum C_i da_i=0$. The form
\[
               V(c-u)\,du-\lambda V(A-a)\,da                       \tag{2}
\]
cannot be reduced to such a single multiple either. In particular both displayed coefficients must be nonzero as germs, and $da/du$ cannot be a regular state evaluation.
   
These conclusions include reductions using other genuine regular differential identities. For each indicated scalar form (using $\sum T C_i da_i$ at order one), write it as $\sum b_i da_i$, with any permitted regular reductions, and discard identically zero coefficients. On the actual path there are arbitrarily late *ordinary centers* at which the following ratio is arbitrarily small:
\[
                  \frac{|\sum b_i (a_i)_z|}
                       {\sum |b_i(a_i)_z|}.                         \tag{3}
\]
The parameter $z$ is the penultimate angular coordinate. In fact the same conclusion holds with any fixed earlier regular coordinate used as parameter. This addresses the possibility of non-univalence without a critical point. It does not say one can extend an arbitrary reciprocal derivative across critical values.

## 1. Earlier angular graphs

Use the inverse-list selection of NPR47-07 for the specified event, including earlier positive prices, the contact order and any of the countable algebraic tests under consideration. All statements below use finite supports. For statements about failure on individual paths impose failure itself as the shortening-invariant test; an infinite eligible list then has that same failure on every member. In particular this procedure applies when a formula is first obtained for some selected member in a pair. Expressions involving auxiliary histories below are used to prove the restrictions on that member, without requiring a measurable choice of common support across all paths.

Use the cap of NCC48-02 §1 with $S=s_c$ and $\zeta=(z-z_0)/r$ at a late center. The earlier angular maps and their inverses are holomorphic and univalent on fixed relative disks along this path. To see this, each prior forward map is analytic on such a disk by the separated monic coefficients in NPR47-08 §1. Its derivative in angular units tends to the finite positive height ratio by NLT43-1 (or the positive-price case of N371). The image has comparable height there, and the derivative on the rescaled disk is bounded by interior estimates. Shrinking by a fixed fraction, the derivative differs from its center value by a small relative amount, giving both univalence and a fixed relative inverse disk by Rouché. Compose finitely many such inverses. Hence, on a common small fixed $\zeta$ disk, each $a_i$ has the two bounds (1) of NCC48-02, and
\[
         |(a_i)_{\zeta\zeta}|\le C |(a_i)_\zeta(0)|                 \tag{4}
\]
on a smaller disk by distortion. These estimates use the univalent physical charts, not physical through maps. The single last step is analytic there with $c_\zeta=O_*(S)$ and its image is in a buffered relative output disk.

All earlier state variables and the ordinary mark can be followed on this small disk, with $O_*(S)$ variation. For a direct justification prescribe the earlier positions and $c$ just constructed. The intrinsic $G(c)$ has derivative $O_*(1)$ on the buffered output disk by NPR47-03 and NPR47-05. Solve low input values successively from the last edge back through the preceding actual zero equations and use the memory equations; equivalently use (1) in the first entry to move the mark. The ordinary mark pressure pivot persists in fixed state buffers. The crossed input derivatives have already canceled in (1), with $P=G'+E$ for a regular column $E$. The resulting holomorphic state ODE has right side of norm and state Lipschitz bound $O_*(S)$ in $\zeta$, as in NCC48-02 §2. Thus all the original identities continue on this disk in the analytic formulas, with the asserted variations. In particular $A_\zeta=O_*(S)$. All uses of the system are for analytic continuations of the actual germ.

## 2. Regular coefficients from extra histories

When a formula uses a regular evaluation involving a second supporting history, we do not assume that its branch reaches this whole input disk. The following replacement suffices. Suppose on the true path a relation
\[
              \sum D_i\,da_i + D_A\,dA+D_c\,dc=0                  \tag{5}
\]
holds, with regular analytic evaluations on a fixed finite supporting chart all of whose low depths are $\le C S$. It suffices here that the additional support consists of other marked inverse histories sharing $c$. At every sufficiently late center the same relation with **all coefficients frozen at the center** has error $O_*(S^2)$ in the $\zeta$ derivative on a fixed smaller disk. This conclusion refers only to the functions $a_i,A,c$ of §1.

Indeed, by the finite diagram regular differential equations of N347 and the remaining clocks in NPR47-02, the coefficients have remaining sup oscillation $O_*(S)$ on the actual path. This follows by Brownian modulus in the combined clock, or the stopped martingale estimate of NPR47-03 for each regular scalar. More precisely one can allow $S\exp(CD(N))$ as in NCC48-02 for these oscillations. On any fixed countable choice of eventual bounds, after an ordinary restart the conditional probability of the event of obeying the bounds and joint terminal completion tends to one along it. Use the common normalized motion and its input disk Brownian clock. At a late rational time its fresh input has a fixed positive probability of making a loop enclosing a small concentric disk before leaving the disk of §1. This probability is bounded below by scaling and the buffered planar loop test. On paths in the successful terminal event, no earlier loss can intervene before that loop, since the input is then strictly interior and the entire diagram goes to common death. Thus an actual loop exists on which (5) holds with coefficients differing from the frozen ones by $O_*(S)$ throughout. By (1) of NCC48-02 and §1 here the frozen expression in the $\zeta$ derivative has size $O_*(S^2)$ on the loop. It is holomorphic throughout the disk independent of the extra histories, so the maximum principle applies to the enclosed disk. Continuity and fixed slack in constants extend the estimate to all late centers. This uses the same countable restart, conditional event and buffered loop reasoning as NPR47-06 §3.

## 3. A primitive on the output disk

For the three forms in the statement, there is a holomorphic function $B(c)$ on the physical image of a fixed relative output disk (depending on the center), such that on a fixed smaller input disk
\[
               \sum b_i(0)(a_i)_\zeta=B(c)c_\zeta+O_*(S^2).         \tag{6}
\]
First consider the original forms. At order one take $B=T(0)(G'(c)+E(0))$, since $P=G'(c)+E$ in (1). At order two we have $P=\lambda p$. The term $\lambda\,dc$ is approximated as stated using the first entry with $E,p$ frozen. To treat $dA$, if $G'$ is regularly determined on any finite supporting diagram then $G''=O_*(1)$ on the buffered relative output disk by NPR47-05. Also $\lambda$ has a regular nonzero limit. At the true zeros $dP=P_2\,dc$, so
\[
                  dA=\frac{T P_2}{\lambda\, T p_2}\,dc .
\]
Here $P_2=G''(c)+D G'(c)+E_2$ with $D,E_2$ regular. Freezing the coefficients, including $\lambda$ since its variation is $O_*(S)$, gives the desired intrinsic approximation. In the other case NPR47-05 gives a member with $dA=\Theta\,dc$, $\Theta$ regular on a pair. For that member apply §2, giving (6) once again. This is the only point requiring a selected member for the original forms.

At order four, the determinant computation of NPR47-04 §2 at $l=0$ gives
\[
       R_4\,dc=K\big[V(c-u)\,du-\lambda V(A-a)\,da\big]
\]
with $K$ a nonzero constant multiple of $\det(P,P_2)/(\lambda p^1)$, a regular nonzero pivot by NCC48-01. The derivative bounds (2) of NCC48-02 hold for this support by the same second-jet result. With hats as in NCC48-02 §4, $R_4=\widehat R_4(c)+O_*(S)$ on the disk. Indeed the common fourth intrinsic derivative cancels in $\widehat P_4-P_4$, and the changed row $(-h_1,1)$ costs $O_*(S^2)$ or better by the same segment integration, multiplying at worst $O_*(S^{-1})$. All remaining terms have $O_*(S)$ differences. Freeze $K$ in the displayed equation, using $|u_\zeta|+|a_\zeta|=O_*(S)$, to obtain (6). In particular none of the three original forms vanishes identically, since $R_m$ is a nonzero germ and the order-two form is $(\lambda\,dc-dA)$, whose identical vanishing would force $R_2=0$ by differentiation of $P=\lambda p$ and pressure independence. Regular differential substitutions in (6) follow by §1 or §2.

## 4. Cancellation

If (3) is bounded below on the eventual tail by a fixed positive number, the derivative of $H(\zeta)=\sum b_i(0)a_i(\zeta)$ at zero has modulus at least a fixed positive fraction of $\sum |b_i(0)(a_i)_\zeta(0)|$. This sum is at least $S^{1+o(1)}$ by (4) and the center derivatives in §1, using a nonzero coefficient pivot. By (4), on a fixed smaller disk the derivative stays within half its central modulus. The segment lower bound of (1) in NCC48-02 thus holds for $H$, and (6) yields univalence of $c$ by the same primitive argument as there. NPR47-08 rules this out. One retained nonzero term has ratio one identically, so is impossible.

This argument rules out near-critical paths controlled by one dominant derivative term at every sufficiently late time. It does not rule out repeated cancellations between distinct physical derivatives on sparse sets of times. The true two-entry jet estimates and marked comparison remain necessary for (6). 
