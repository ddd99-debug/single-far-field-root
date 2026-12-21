# Cost of imposing a complete critical group at a fixed starting member

## LT4. The inverse transform and the observed decay rate

For fixed $D>D_1+1$, use the inverse Fourier transform on the vertical line in (LT.6):
$$
        h(t,\theta)=\frac{e^{Dt}}{2\pi}
                       \int_{\mathbb R} F(D+iy,\theta)e^{iyt}\,dy . \tag{LT.7}
$$
All operations with fixed derivatives are justified by (LT.6); the weighted functions are Schwartz by the derivative bounds there. The integral is independent of $D$ by Cauchy's theorem on finite rectangles and the uniform decay on the horizontal sides. Sending $D$ to infinity for $t\le0$ proves vanishing there, and conjugation symmetry gives reality. Fourier inversion on each vertical line gives (LT.2) and uniqueness in the stated class.

If $h$ vanishes below $a$, the uniform integrability in (LT.7) after a fixed exponential weight gives $|F(n,\theta)|\le C_a e^{-a n}$ for all sufficiently large integers. Conversely suppose for some $a>0$ this estimate holds. At fixed $\theta$ and on either component, choose an integer $n_0>D+1$. Then $F(n+n_0,\theta)$ is the $n$th moment of
$$
             d\mu(x)=x^{n_0-1} h(-\log x,\theta)\,dx,\quad 0<x<1 .
$$
This finite real signed measure has continuous density on the open interval. Its Cauchy transform $\int d\mu(x)/(z-x)$ equals the moment series in $1/z$ for $|z|>1$. The series converges for $|z|>e^{-a}$ and is real on the real interval $(e^{-a},1)$. In the upper half-plane outside the smaller disk it agrees with the actual Cauchy transform by continuation. The imaginary part of the latter on approaching an interior point of this interval from above tends to $-\pi$ times the continuous density there: split off a fixed small interval about the point, use the ordinary Poisson kernel and let the interval shrink. Consequently $\mu$ vanishes on the interval. This proves $h=0$ for $0<t<a$, giving (LT.3) by taking all smaller positive exponents. When the rate is infinite the two conormals agree on the entire open face by analytic continuation from the real collar, hence there is physical matching by the gluing theorem. Conversely any match forces exactly this pair of modes by the leading directions and complete doublet as in ZC10, so (LT.1) is identically zero.

## LT5. Upper bound by complex continuation of the true fields

Take any sequence in LT1 and pass to a subsequence approaching the indicated limsup $M\in[0,\infty]$. For its two discrepancies $F_\ell$ we need only the polynomial bound of PD4, not (LT.6). It is uniform on $\Re w>D$ for a common sufficiently large $D$:
$$
                    |F_\ell(w,\theta)|\le C |w+1|^B .              \tag{LT.8}
$$
Indeed the real charts have bounded smooth norms on a common collar, the joint cubic bound is uniform and the initial lifts are bounded in energy. All constants in PD2–PD4 to the fixed evaluation order can be taken uniform, including the box radius and the polynomial loss in the inverse. The same is true for the normalization and $2u$ factor by the fixed-frame conventions. For each fixed sufficiently large real $x$, $F_\ell(x,\theta)\to F(x,\theta)$ by continuity of the true inverses and smooth evaluation on that open patch. One may use the bounded bordered inverse of the fixed member after pullback and the actual frame convergence, so no variable-pole resolvent is needed.

Fix such $x>D$. On each meridian the distinct zeros of $F_\ell$ in the group have real coordinates $w_{\ell i}=1/u_{\ell i}(\theta)$, which eventually all exceed $x$. Divide the bounded holomorphic functions from (LT.8) by the finite half-plane Blaschke product at these zeros. At $x$ this gives
$$
  \frac{|F_\ell(x,\theta)|}{(x+1)^B}
    \le C\prod_i\frac{w_{\ell i}-x}{w_{\ell i}+x-2D}
    \le C\exp\!\left[-2(x-D)\sum_i\frac1{w_{\ell i}-D}\right].
                                                                    \tag{LT.9}
$$
Apply the ordinary maximum principle after mapping to the disk, where each finite product tends uniformly in modulus to one at the bounding circles. For the second inequality use $\log((1-y)/(1+y))\le-2y$ for $0<y<1$. The sum in (LT.9) has limit $M$ since its terms equal $R_{\ell i}(1+o(1))$ uniformly. Thus for $M=\infty$ we have $F=0$ on the real interval. Otherwise (LT.3) gives $T\ge 2M$. This proves the upper bound. Notice the use of actual zeros on one perturbed pair per group; multiplying estimates from **different** members into a single product would be invalid.

## LT6. Exponential precision on the required angular strips

For the converse fix $0<A<\min(T,1)$ and take the current U10 member, with no old line constraints required in this construction. Use the Y2 collar and a strictly positive width margin $d_+>d>d_{\min}>0$ for the start. On every real reference line $s=R\in[r,2r]$ the unprojected discrepancy of Y14 is bounded by $C_A e^{-A/(3r)}$ for small enough $r$. Indeed $u=R+\mathrm{flat}$ uniformly, and (LT.2) with the gap gives the bound $C_A e^{-A/u}$ on the real data. The factors converting between the two readings are bounded. On the larger angular lines $\chi_+(R)=d_+ R+\sigma(R)$ the same discrepancy has a polynomial bound in $1/r$ through the required fixed derivatives by Y2–Y3. The norm of the real data with no derivatives and the larger norm give for any fixed $p$
$$
      \left\|\frac{p_Q-p_E}{2R}\right\|_{\chi(R),p}
                   \le C_A e^{-a A/r},\qquad R\in[r,2r] ,         \tag{LT.10}
$$
where $a>0$ is fixed independently of $A$. In fact $\chi(R)\le(1-\mu)\chi_+(R)$ for small $r$ with some $\mu>0$. Reserve half this margin to absorb $(1+|l|)^p$ with polynomial losses, and use Hölder's inequality on the Fourier sums with a fixed positive fraction of the unweighted real exponent. This argument does not need a transform estimate on complex angles.

Choose $m=\lfloor c A/r\rfloor$ with $c>0$ to be specified independently of $A$, and $R_i=r\exp((\log2)i/m)$. Use the group controls of ZC3 with no earlier factors and with the original direction $\mathcal D$ in V1. The extra fast direction (ZC.5) was only needed there to recover the physical graph when complex bounds were being lost. It is unnecessary here. The estimates ZC4 through ZC7 apply unchanged with the following numerical conventions. Fix the small $\epsilon_0$ of ZC5 and require $c\le\epsilon_0$. Then $mr\le\epsilon_0$, $\tau=\epsilon_0/m\ge r$, $K_i=\tau R_i\gtrsim r^2$, and $\tau\to0$. These are the only bounds from (ZC.4) used in the inverse estimates with no older groups. There is no first nonzero line. The bare basis velocity has bounded output before taking the transverse norm, so the new amplitudes for the scalar margin cost at most $C/K_i$ and (ZC.18) suffices. In particular the polynomial real and shifted costs and the inverse margins are exactly those in the proof of ZC8.

## LT7. New controls on one common complex disk

For each new line control the absolute complex bound, including the $|u_0'|^{-3}$ weight of LT2 and compact positive norms, is at most
$$
             C r^{-B} e^{C_* m}\|a_{\rm line}\|_2                 \tag{LT.11}
$$
on the reference disk of Y19. The same exponential constant can be used for any fixed finite list of the higher radial weights and angular orders there; the polynomial and its constant can depend on the list. To see this, the two sinc powers have modulus at most $e^{C/\tau}$ throughout the right half-plane by (ZC.6). For the radial exponential use
$$
   \left|\exp[-(\sqrt v+1/\sqrt v-2)/\tau]\right|
       \le e^{2/\tau}\exp[-c_1(\sqrt{|v|}+1/\sqrt{|v|})],
$$
since $\tau\le1$. All factors polynomial in the radial variables and $|l|$ can be handled as in Y19, with $1/\tau\le1/r$ also available and $|\Im\theta|\le c_2\Re u_0'$ for a fixed $c_2>0$. No cross-group factors are needed. The compact chart version uses $\Re U_*>0$ and the angular damping of Y9. The constants in the exponent of (LT.11) come only from the sinc powers, $2/\tau$, and the fixed relation $\tau=\epsilon_0/m$. Taking the absolute sum over $m$ controls costs an additional polynomial. This proves (LT.11) with $C_*$ independent of the later real or complex derivative orders and of $A$.

Choose $c>0$ once so that $c\le\epsilon_0$ and $C_* c<a/32$, where $a$ is from (LT.10). We next show that the actual amplitudes and their total cost can be taken sufficiently small to absorb (LT.11). It is important that no exponential weights in the radial disk need to be used in the real or angular-shifted inversion.

## LT8. Choice of cutoff and nonlinear estimate

Choose the retained grade $n$ in Y17 large enough for every **fixed** order of accuracy requested. We detail the dependence on the starting index in Y15–Y16. The index can exceed (Y.32); that formula was used only as a lower bound to make the tail estimates hold. We can take an integer $N_0$ such that
$$
   \log N_0=o(1/r),\quad \log N_0\ge r^{-3/4},\quad
          \text{every required initial truncation error}
                             \ \le e^{-2a A/r}.                     \tag{LT.12}
$$
For the last condition take all the finitely many real, shifted and absolute complex norms used in this correction, including the fixed extra orders in LT2 needed for accuracy. The untruncated U member is fixed as $r\downarrow0$. Its angular cutoff at $\lfloor\sqrt{N_0}\rfloor$ has errors smaller than all powers of $N_0$ in those norms, by smoothness, LT2 and the extra margin in Y2. This includes the signed cutoff on the negative arm in U10. For any $\gamma>0$, $N_0=\lceil e^{\gamma/r}\rceil$ therefore suffices for all sufficiently small $r$, by taking an inverse power with exponent larger than $2a A/\gamma$. Let $\gamma$ decrease to zero in steps and retain the stated lower bound. This proves (LT.12). The costs of the true initial evaluations at the new lines, including their number and the change caused by retuning, are polynomial in $1/r$ by Y15. Hence the initial total error (Y.30) is at most $e^{-a A/(2r)}$ for all sufficiently small $r$. All earlier seam equations through $n$ were exact before this truncation.

Use Y16 at $N=N_0,N_1,\ldots$ with $N_{j+1}=\lceil N_j(\log N_j)^4\rceil$. In (Y.33) all constants or exponents can be fixed independently of small $r$, for the requested fixed orders and fixed $A$. Indeed the additional powers of $1/r,m,1/\tau,1/K_i$ in ZC8 are polynomial and absorbed by powers of $N$; the starting graph, width budget and finite grade are fixed. The real tail $\exp[-c'(r\sqrt N)^{1/3}]$ still beats $e^{-c''(\log N)^2}$ uniformly for $N\ge N_0$, and the remaining truncation tails use the bandwidth of M3. The central powers of $N$ for the absolute bounds of LT2 can be included in the exponent of the update costs, and for (LT.11) include only the polynomial prefactor in these powers. Thus for a fixed large $L$ the cost per step in all these norms, with the common exponential factor of (LT.11) omitted, and in the sum of the line amplitude norms is at most $C N^L E_*$. The same $L$ may be enlarged to give the real recurrence (Y.33).

Here is an explicit summation. Put $B_r=e^{-a A/(4r)}$ and fix $P>2L+10$. At the first index the bound
$$
                         E_*\le B_r N^{-P}                         \tag{LT.13}
$$
holds by (LT.12). It propagates in (Y.33). Indeed $C N^{-4}$ and $C B_r N^{2L-P}$ are smaller than any required negative power of $\log N$, and the term $C e^{-c''(\log N)^2}$ is bounded by $B_r N^{-2P}$ for $N\ge N_0$ by the lower bound in (LT.12). This gives (LT.13) at $N_{j+1}$ for small $r$. The total change costs at most $C B_r$ before restoring the exponential in (LT.11). The resulting full complex cost is at most
$$
                        C B_r e^{C_* m}\le C e^{-a A/(8r)} .        \tag{LT.14}
$$
All required polynomial neighborhoods of the true line inverse, of the scalar margin, of the finite seam solve and of the three-control retuning are retained by these bounds. The reasoning can be applied inductively up to the first putative exit from any such neighborhood, which the summed estimate prevents. For fixed $r$ the original superpolynomial improvement in Y16 also gives convergence in every other fixed real or complex order. This realizes the exact first retained grade and the entire group at once.

Now hold this finite group fixed in Y17 and its limiting procedure, with arbitrary summably small tolerances in the designated orders. The factor $e^{C_*m}$ for each subsequent line correction is a fixed finite number at this stage. The complex weight and high-order conventions in LT2 can again be imposed with arbitrarily small tolerances in the designated fixed orders, taking $n$ initially sufficiently high for the first high pulse. These subsequent changes can be made smaller than the right hand side of (LT.14) in all requested orders. The physical graph estimates follow by the final paragraph of LT2, including the common cubic norm on a smaller joint domain. All constants in the exponential rate may be chosen the same for every fixed finite list of orders; only the small-radius thresholds need change. Choose increasing finite lists as $r$ decreases to get convergence in every fixed real order while retaining the same spacing constant $c$. Smooth parameter convergence gives the required frame and energy convergence as in U10. The resulting $u$ coordinates have uniformly flat shifts relative to $s=R_i$ by the additive chart and bounded low orders. Thus $\liminf m r=c A$ gives $\mathcal M\ge c A$. Taking all such $A$ proves the lower bound in (LT.4). If $T=\infty$ the fixed member itself gives groups of arbitrary mass, by LT4. This completes the proof.

The dichotomy at $T>0$ concerns the existence of **one group per nearby geometry with uniform radial complex bounds**. Repeating LT8 at each new member does not by itself preserve its transform gap. A bound on cumulative deformations that uses this result would have to control precisely that change. The within-member divergent sequence of ZC avoids it by allowing the complex growth in (ZC.3).
