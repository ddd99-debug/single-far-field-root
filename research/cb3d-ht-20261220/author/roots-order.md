# Does one prescribed plane determine every legal three-dimensional Dirichlet obstacle?

## A one-way displacement test with capacity exceptions

This author calculation continues [roots-shift.md](roots-shift.md). All geometric and physical notation is as in §§1–3 there. In particular the graphs are smooth legal radial materials with transverse crossings, the comparison shell (J1) has fixed physical thickness, and the given plane has coefficient one. We retain the exact angular threshold (U2) while replacing (U1) by a one-sided condition. Directly testing both equations with each other's fields would require the opposite inclusion as well. We show how to avoid it.

## 1. Statement

For a subset $E_R\subset P$ say it has vanishing scaled capacity if there are smooth $0\le\eta_R\le1$ equal to one near $E_R$ and satisfying
\[
              \int(\eta_R^2+R^{-2}|\nabla\eta_R|^2)\,d\omega
                                                     \longrightarrow0 .
                                                                    \tag{V1}
\]
The local depth $o-c\le D+o(1)$ on $P$ and the numerical condition (U2) still hold. Independently for each sorted height $a_*\in\{o,c\}$ suppose that a set of integers $\mathcal N_*$ contains intervals of consecutive integers of arbitrarily large lengths. For every **fixed** $n\in\mathcal N_*$ assume
\[
               a_*(S_R^n\omega)\ \ge\ a_*(\omega)-\delta_{R,n}
                   \qquad(\omega\in P\setminus E_{R,n}),            \tag{V2}
\]
where $\delta_{R,n}\to0$ and (V1) holds for $E_{R,n}$. The errors, exceptional sets, and allowed displacement sets may differ for the two surfaces. There is no required rate, nor any uniformity as $|n|$ grows.

**Claim.** There cannot be exact matching throughout such a sequence. For instance it suffices that (V2) hold for the **single step** $n=1$ on each sorted surface, with the permission to use $n=-1$ instead on either surface separately. Indeed on a slightly smaller fixed neighborhood of the tested point, every fixed number of those steps stays inside the original window for large $R$. Their inequalities telescope, and any fixed finite union of rotated exceptional sets of vanishing scaled capacity has the same property. For the latter sum the cutoffs and smoothly saturate at one. This gives (V2) on positive or negative integers separately.

The possibility of large local drops in the reverse direction is real. For example along consecutive displacement cells an offset can rise by a fixed amount in one step and then fall by increments tending to zero over an increasing number of cells. No small supremum bound on the two-sided difference follows. The capacity permission also allows exceptional fine spikes of either sign when (V1) holds. Ordinary small area alone would not justify (V1).

## 2. Keeping energy away from the exceptional sets

Assume equality and use the two actual auxiliary totals $U=Y,Z$ from §3 of the shift calculation. Fix the cutoff $\chi$ of §5 there, after choosing its support small enough for the final spectral gap, and keep a smaller patch $P_0$ where $\chi=1$. In §4 of that proof we have the actual bound $\int_{\widehat X\in P_0}|w|\,dX\ge cR^2$ and a global bound $\int |w|^2\,dX\le C R^2$ on the chamber field $w=Y-Z$.

We use a common smooth cutoff $\chi_R$ in place of $\chi$. Choose $m_R\to\infty$, $m_R/R\to0$ so slowly that $m_R^2$ times the quantity in (V1) tends to zero for every one of the countably many fixed tests in (V2). This is possible by choosing successively larger starting indices for every finite initial list. In the construction of $G_R,J_R,\zeta$ in §6.1 of [roots-grazing.md](roots-grazing.md), enlarge the integration shell defining $G_R$ to $[R-H-12,R+12]$ and use this $m_R$. Put
\[
                         \chi_R=\chi\,\zeta(J_R/K_*).
\]
For a sufficiently large **fixed** $K_*$ the removed angular area on $P_0$ is at most $C/K_*$. In the fixed physical shell its loss in the displayed $L^1$ lower bound is at most $C R^2/\sqrt{K_*}$ by Cauchy–Schwarz. Thus $\|\chi_R(r/R)w\|_{L^2(dr\,d\omega)}$ stays bounded below by a positive constant. The uniform derivative estimates are
\[
                  \|\nabla^j\chi_R\|_\infty
                             \le C_j (R/m_R)^j\qquad(j\ge1).        \tag{V3}
\]
Indeed each angular derivative of the positive kernel for $J_R$ is bounded in modulus by that kernel times the corresponding power and a constant. The product rule on the transition gives (V3).

For each fixed $n$ and for radii in the shell $R-H-8\le r\le R+8$, the normalized fields $u=(r/R)U$ satisfy
\[
         |u(r,S_R^n\omega)|\le C m_R
                              \qquad(\omega\in\operatorname{supp}\chi_R)
                                                                    \tag{V4}
\]
for all sufficiently large $R$ depending on $n$. In fact $J_R$ is bounded there, and the unit physical balls at the shifted points stay in the angular neighborhood of radius $O(m_R/R)$ in the positive kernel. The local mass estimate and subharmonic lift of §6.1 there apply to the own fields. The pointwise values of $Y,Z$ are either those of the own fields or zero. The constants in the resulting estimates can be chosen independent of each fixed $n$ once $R$ is sufficiently large for that $n$.

For one of the sorted surfaces set $g(\omega)=e^{i\tau\alpha(\omega)}$ and define for all fixed integers $n$
\[
               u_n(r,\omega)=\chi_R(\omega)g(\omega)^{-n}
                                                 u(r,S_R^n\omega). \tag{V5}
\]
The notation suppresses $R$ in $u_n$. These fields have uniformly bounded energy and the free annulus derivative bounds of §2 of the shift calculation. Their sources cost $o(1)$ in the fluid by (V3). The one-sided translation estimate (U5) holds on the individual domains, with constants independent of any fixed finite list after taking $R$ large enough for the list.

For the cutoff $\eta_{R,n}$ for the exceptional set in (V2), and a fixed $0\le h<1/4$ or a sequence in that interval, we have in the interior shell of the tests in §§2.1–2.2 of the shift calculation
\[
             \|\eta_{R,n}\mathcal S_h u_n\|_{H^1_R}=o(1).
                                                                    \tag{V6}
\]
Here $\mathcal S_h v(r)=v(r-h)$ and the squared space norm integrates $|v|^2+|v_r|^2+R^{-2}|\nabla v|^2$ against $dr\,d\omega$. To prove (V6), first use (V4) for the mass term and the term with derivative of $\eta_{R,n}$. For the derivative of the field test its unshifted equation by the field times $\eta_{R,n}^2$ and a squared radial cutoff with fixed enlarged margins. The term from the differentiated cutoffs is bounded, after absorbing half of the weighted gradient integral, by $C m_R^2$ times the capacity expression in (V1). The source is $o(1)$ in mass against a bounded test in mass. This proves the weighted gradient bound as well, and shifting $r$ within the margins preserves it. The interval trace inequality gives the same smallness in angular mass at $S=R+2$ if needed. In particular we are allowed to remove this exceptional set from the test, without any uniform Lipschitz requirement on the walls.

## 3. The directional tests that are actually available

Use the coordinate $s=r-R$ on a fixed interval $I=(-H-4,5)$, with the smaller free annulus $J=(3/2,5/2)$ in that coordinate. Define the following bounded sesquilinear forms, linear in the first entry:
\[
 \begin{split}
 B_{\eta,h}(v,z)
    &=\int_I\int\big(D_rv\cdot\overline{D_r(\eta\mathcal S_h z)}
                                 -v\overline{\eta\mathcal S_h z}\big)
                                                              d\omega\,ds,\\
 B_\partial(v,z)
    &=\int_{-H-1}^{2}\int\big(D_r v\cdot\overline{D_r z}-v\bar z\big)
                                     d\omega\,ds-\langle v_r(S),z(S)\rangle .
 \end{split}                                                        \tag{V7}
\]
As there, $D_r=(\partial_r,r^{-1}\nabla)$ and $\eta$ in this section is a fixed smooth radial cutoff supported in $(-H-1,5/2)$, unrelated to the exceptional cutoffs. Take $0\le h<1/4$.

For every $n\in\mathcal N_*$ and also $n=0$ one has for each of these forms
\[
                             B(u_0,u_n)\longrightarrow0 .           \tag{V8}
\]
For $h>0$ and large $R$, the test $(1-\eta_{R,n})\mathcal S_h u_n$ has zero trace on the own wall of $u_0$. Indeed at $r=a_*(\omega)$ one has $r-h\le a_*(S_R^n\omega)$ off the exceptional set. Test with the radial factor $\eta$ as well, then remove the exceptional cutoff by (V6). The source terms tend to zero. For $h=0$ first use $h_R=\delta_{R,n}+R^{-1}$ with the errors taken nonnegative. This is admissible and tends to zero, so drop the shift at cost $o(1)$ by (U5). The same procedure for $B_\partial$ preserves the boundary pairing since the shift tends to zero in trace mass, and $v_r(S)$ is bounded there. For $n=0$ the own field tests require no exceptional removal. All identities are on the original domains, with the compact tests understood by zero extension. We have not proved (V8) with arguments interchanged.

## 4. Averaging and the missing reverse tests

We show for the same $u$ that
\[
              \|u_1-u_0\|_{L^2(-H-1<s<2,\ d\omega\,ds)}
                                               \longrightarrow0 .   \tag{V9}
\]
Along any subsequence take a further subsequence on which all the following pairings converge on each pair of the countably many $u_n$:

* the inner product associated with
\[
  \|v\|_{\mathcal H_R}^2=\int_I\big(\|v_r\|_2^2+\|v\|_{1,R}^2\big)\,ds
               +\int_J\big(\|v_{rr}\|_2^2+\|v_r\|_{1,R}^2+
                                                   \|v\|_{2,R}^2\big)\,ds ,
\]
* the mass inner product on $-H-1<s<2$,
* the forms (V7) for a countable $C^1$-dense collection of the radial tests, $h=0$ and positive rational $h<1/4$, and the terminal form.

All are bounded by the stated norms, using the trace inequality in $J$ for the last form. Divide the space of formal finite linear combinations of vectors $x_n$ by the null space of the first limiting product and complete. This gives a Hilbert space $\mathcal H$ on which the other forms are bounded. This construction is only to take limits of fields already defined at each finite geometry.

Every limiting form is invariant under simultaneous index shifts by one. Indeed
\[
          u_{n+1}(r,\omega)
                    =g(\omega)^{-1}u_n(r,S_R\omega)+o_{\mathcal H_R}(1)
\]
for each fixed $n$. The shifted cutoff differs by $O(1/m_R)$, also in each of the needed scaled derivative norms by (V3) and the shift distance $O(1/R)$. The remaining phase difference for fixed $n$ is $O_n(1/R)$ with bounded scaled derivatives of that order. The uncut solution has the required uniform energy and free annulus bounds, so the product errors tend to zero. Rotations preserve all the integrals, and multiplying both entries by the same radial-independent unit phase contributes only scaled derivatives $O(1/R)$. This proves invariance, including for the translated radial tests and the free boundary term.

Consequently $x_n\mapsto x_{n+1}$ extends to a unitary operator $T$ with inverse given by the negative shift. Denote the orthogonal projection onto its invariant vectors by $P_T$. If $I_j$ are any consecutive integer blocks in $\mathcal N_*$ with lengths $N_j\to\infty$, then
\[
        N_j^{-1}\sum_{n\in I_j}T^n x_0\longrightarrow P_T x_0 .
\]
Indeed this is exact on invariant vectors, has norm at most $2\|z\|/N_j$ when applied to $(1-T)z$ by telescoping, and such vectors span a dense subspace of the orthogonal complement by unitarity. This also proves convergence with the shifts reversed. The bounded operators representing the invariant forms commute with $T$, hence with $P_T$.

For $B$ any one of the limiting forms (V7), (V8) therefore gives
\[
       B(x_0,P_T x_0)=0,\qquad B(x_0,x_0)=0,\qquad
                         B((1-P_T)x_0,(1-P_T)x_0)=0 .              \tag{V10}
\]
The last assertion uses commutation with $P_T$ and orthogonality, not Hermitian symmetry of $B$. It is this identity that avoids using the unavailable tests for the reversed inequalities.

### 4.1. Returning to the physical stress

For each fixed $j$ use on the finite geometries
\[
              V_j=u_0-N_j^{-1}\sum_{n\in I_j}u_n .
\]
Choose a diagonal subsequence with $j\to\infty$ slowly, using the preceding limiting pairings at each finite $j$. More explicitly, for the first $j$ listed forms and the two products require their values on $V_j$ to be within $1/j$ of the corresponding values on $x_0-N_j^{-1}\sum_{n\in I_j}x_n$. We may also enforce all the following fixed-list bounds before increasing $j$.

1. The energy norms, free annulus estimates and (U5)–(U6) for $V_j$ have a common bound by summing the individual estimates with total absolute coefficients at most two. The constants in (U5) depend just on the uniform energy and source bounds. The translated intervals in those estimates are unchanged.
2. The impedance error in (U3) tends to zero for $V_j$. For each fixed $n$, the scattered part of $u_n$ has commutator error $o(1)$ in order minus one by (J9) with the factor $\chi_R g^{-n}$, and in mass by free annulus interpolation. The incident part of $u_n$ differs from that of $u_0$ by $o(1)$ in the scaled order-one trace norm and the radial derivative in mass, since $S d\cdot(S_R^n\omega-\omega)=n\tau\alpha(\omega)+O_n(R^{-1})$ with the same smooth error estimates. Here (V3) suffices for all differentiated cutoff products. The common incident parts cancel in $V_j$. We can require the maximum of these errors over the finite block to tend to zero.
3. In the free annulus the sources have summed coefficient-weighted norm tending to zero, as for each fixed $n$. Thus the stress derivative estimate used in §2.3 of the shift calculation applies there.

By (V10) the quadratic forms (V7) now tend to zero on the diagonal fields. For radial cutoff tests the uniform bounds extend this conclusion by $C^1$ density. In particular (U7), (U8) and the fixed-$h$ subtractive identity following (U8) hold for these fields, with $h$ in a sequence of positive rationals decreasing to zero. This is everything used in the remainder of §§2.2–2.3 of [roots-shift.md](roots-shift.md): polarization gives the nondecreasing limiting stress, and the terminal imaginary flux gives zero stress in the free annulus. It follows that the interior mass of $V_j$ tends to zero. No assertion that $V_j$ solves an equation across all the intervening walls is required or made.

The limiting interior mass seminorm of $(1-P_T)x_0$ is thus zero. It is invariant under $T$, so $x_1-x_0=(T-1)(1-P_T)x_0$ has zero interior mass seminorm as well. This proves (V9) along the further subsequence. Failure of (V9) on the original sequence would give a subsequence with interior mass bounded below, proving (V9) in full.

## 5. Consequence for the chamber

Apply (V9) first to $Y$, then to $Z$, using the same $\chi_R$ and the respective sets in (V2). Subtract and commute the cutoff through the small rotation using (V3). This proves (U10) for $W=(r/R)\chi_R w$, even though the two sorted surfaces may have used opposite directions and disjoint lists of large displacement indices. The chamber mass is bounded below by §2. In (U13) the angular cutoff error now tends to zero by (V3), and the radial inequality (U14) is unchanged. The full angular spectrum argument of §5 of the shift calculation gives precisely the same contradiction under (U2).

The averaging takes a limit of actual solutions with a prescribed one-sided height comparison. It gives no restriction if the two sorted profiles fluctuate substantially in both directions with no displacement sets of the stated kind. It has not turned arbitrary rough geometry into a periodic wall, and it does not settle the full CB problem.
