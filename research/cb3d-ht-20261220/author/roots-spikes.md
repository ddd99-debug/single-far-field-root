# Does one prescribed plane determine every legal three-dimensional Dirichlet obstacle?

## The outer envelope must vary on fixed physical scales

This author calculation strengthens [roots-grazing.md](roots-grazing.md). The reference spheres can now pass through the two walls. The portions crossing the reference may have arbitrarily large capacity. The proof uses the **true chamber conormals under matching** to pass the prescribed plane load through those portions. Removing sparse regions by area alone would fail for generic scattering, as illustrated by [roots-rough.md](roots-rough.md).

## 1. Statement

Use the full Dirichlet single-plane setup of §1 of the grazing calculation with the same normalization, transverse smooth radial walls, shell (J1), condition $\beta_+D<\pi$ of (J2), and cutoff family (J3). Write
\[
                 o=\max(a,b),\qquad c=\min(a,b).
\]
The single incident wave has coefficient one and the compared fields are the true own totals with Sommerfeld outgoing corrections. Replace (J4) entirely by
\[
       \rho_i\in[R-H,R],\qquad
       \epsilon_R:=\sum_i\int\chi_i^2
          \left(|o-\rho_i|+(\rho_i-D-c)_+\right)d\omega\to0 .       \tag{W1}
\]
**Claim.** Equality of the complete complex columns is impossible along such a sequence. No pointwise comparison with $\rho_i$ is made in (W1). When $D=H$ the second term vanishes automatically, and there is no extra assumption on the inner wall. The assertion applies to the half-turn case as well as general radial pairs meeting the stated hypotheses.

Here is one consequence for an arbitrary hypothetical sequence of matches in (J1). Fix an open patch $P$ compactly contained in
\[
                   0<-\omega_3<\min(1,\pi/H).
\]
For every fixed physical radius $s>0$ there must be a **positive** lower limit of the average oscillation
\[
 \int_P \frac{1}{|B_{\omega,s/R}|}
          \int_{B_{\omega,s/R}} |o(\omega')-o(\omega)|\,d\omega'\,d\omega ,
                                                                    \tag{W2}
\]
where $B_{\omega,t}$ is a spherical disk of angular radius $t$ and its size is angular area. In particular the same family cannot have $\int_{P'}|\nabla o|\,d\omega=o(R)$ on an open patch $P'$ containing the closure of $P$. There is no period condition and no preassigned set of exceptional directions. These conclusions are necessary only in a fixed physical housing as in (J1).

## 2. A source bound specific to matching

Assume equality. Use the zero-extended actual totals $U_A,U_B$, their common exterior field $Z$ extended by zero inside the envelope and
\[
             w=U_A+U_B-2Z,\qquad
             \mu_F=(\Delta+1)F
\]
for any of these extended fields. The connected common exterior gives a single $Z$. The chamber field $w$ is supported between the two radii on each ray and has zero trace on the complete chamber boundaries. On the two open sheets, respectively, its conormal source equals either the inner own source or the negative of the outer source. There is no additional seam measure, by §6.2 of the grazing calculation. Thus
\[
          |\mu_{U_A}|+|\mu_{U_B}|=|\mu_w|,\qquad
                              |\mu_Z|\le|\mu_w| .                  \tag{W3}
\]
In particular **both** true sources are controlled by one field that has very small mass where the chambers occupy small volume after localization. This conclusion would not follow from mere closeness of two arbitrary radial heights.

We retain the first-derivative form of the positivity argument for (J23). Put $W_*=|\Re w|+|\Im w|$. For every smooth compact nonnegative test $f$,
\[
        \int f\,d|\mu_w|\le
              \int \big(W_* f-\nabla W_*\cdot\nabla f\big)\,dX.     \tag{W4}
\]
Indeed each zero-extended positive and negative part of either real component has nonnegative image by $\Delta+1$ as proved there. Add the images and integrate by parts once. We have $|W_*|\le 2|w|$ and $|\nabla W_*|\le2|\nabla w|$ almost everywhere. Compact Lipschitz tests follow by smoothing in the ambient physical space. The first derivatives here are physical gradients, while angular-only derivatives below are denoted $\nabla_\omega$.

Normalize physical integrals for estimates in the shell by $R^{-2}dX$, comparable to $dr\,d\omega$. The scaled squared energy of $w$ there is bounded by (J6) for the two own solutions. Its gradient in each chamber is that of the deeper own solution. All bounds hold on fixed larger shells when needed.

### 2.1. Clipping only high local energy

As in §6.1 of the grazing calculation, use a common cutoff $\eta_R=\zeta(J_R/K_*)$ constructed from the two own shell masses, with $K_*$ fixed sufficiently large and $m_R\to\infty$ sufficiently slowly that
\[
                 m_R/R\to0,\qquad m_R^2\epsilon_R\to0 .
\]
Enlarge the radial margins there to a fixed width greater than $2H+10$. Replace $\chi_i$ by $\widetilde\chi_i=\eta_R\chi_i$. The first bound in (J3) persists with at least half its original constant, both scaled derivative bounds there still hold, and on the new supports the moduli of both own fields throughout the shell are at most $C m_R$. This is the unit-ball mean estimate from that section, with the enlarged margins. In particular $|w|\le C m_R$ there. We abbreviate the new cutoffs again by $\chi_i$ and put
\[
       d_R=\max_i R^{-1}\|\nabla_\omega\chi_i\|_\infty\to0,\qquad
                         b_R=m_R\sqrt{\epsilon_R}\to0 .
\]
In these notations $\epsilon_R$ denotes the original bound before clipping. From (W1) and the radial support of $w$ we obtain
\[
               R^{-2}\sum_i\int_{r>\rho_i}\chi_i^2|w|^2\,dX
                                  \le C b_R^2 .                     \tag{W5}
\]
Similarly the squared weighted mass of either own solution below $\rho_i-D$ is at most $C b_R^2$ in the shell over the same directions.

Choose $s_R\downarrow0$ so slowly that
\[
                  b_R/s_R^2+d_R/s_R\longrightarrow0.
\]
Let $\sigma_i=\rho_i+\lambda_R$ with $s_R<\lambda_R<2s_R$. Choose the common $\lambda_R$ generically so that no graph $a,b$ coincides with its corresponding sphere on a positive-area set, and all the radial traces at these finitely many radii have their almost-everywhere values. The excluded set has measure zero at each finite size. Use a common outside sphere $S=R+2$.

### 2.2. Propagation through the upper excursions

Test the chamber equation by the field times a sum of squared cutoffs $\chi_i^2\theta_i^2$, where $\theta_i(r)$ vanishes below $\rho_i+s_R/8$, equals one from $\rho_i+s_R/4$ through the upper solid range and has derivative bounded by $C/s_R$. Use fixed outer margins. The energy identity for zero-trace solutions and (W5) yield
\[
       R^{-2}\sum_i\int_{r>\rho_i+s_R/4}
                      \chi_i^2|\nabla w|^2\,dX
                        \le C\big(b_R^2/s_R^2+d_R^2\big) .          \tag{W6}
\]
The angular cutoff derivative term uses the global shell mass bound and disjointness. The jump set of the chambers does not cost any angular derivatives in this calculation.

For every finite family of smooth or piecewise smooth continuous functions $\varphi_i(r,\omega)$ in the shell with the summed norm
\[
     \|\varphi\|^2=\sum_i\int_{R-H-2}^{R+3}
               \big(\|\partial_r\varphi_i\|_2^2+
                                      \|\varphi_i\|_{1,R}^2\big)\,dr ,
\]
the following uniform bound holds:
\[
    \sum_i R^{-2}\int_{\sigma_i<r<S}
              \chi_i |\varphi_i|\,d|\mu_w|
                       \le o(1)\|\varphi\| .                        \tag{W7}
\]
It is enough to prove it for Lipschitz functions, including the finite harmonic tests used below. Choose radial cutoffs $\xi_i$ equal to one on $[\sigma_i,S]$, zero below $\rho_i+s_R/4$ and above $R+3$, with $|\xi_i'|\le C/s_R$. Apply (W4) to $\sum_i\chi_i \xi_i|\varphi_i|$. Terms without any derivative on the cutoff are bounded by Cauchy–Schwarz using (W5) and (W6). The radial derivative on $\xi_i$ costs at most
\[
                      C(b_R/s_R+d_R)s_R^{-1}\|\varphi\| .
\]
The angular derivative on $\chi_i$ costs at most $Cd_R\|\varphi\|$ by the global gradient bound and disjointness of the supports. All these costs tend to zero relative to the test norm. This proves (W7). In particular we may use this estimate on the open slab with sharp radial endpoints in the source integral. The estimate majorizes the absolute variation, so differentiating a characteristic function of the slab is unnecessary.

## 3. The physical load at a sphere passing through the material

For either own field put $u=(r/R)U$ and $p_0=(r/R)e^{ir\omega_3}$ as in the grazing proof. Its zero extension is still used. First,
\[
                       \sum_i\|\chi_i u(\sigma_i)\|_2^2=o(1).       \tag{W8}
\]
Indeed $u(o)=0$ on **every** ray by matching and continuity. Integrating the radial derivative between $\rho_i$ and $o$, in either order, gives $\sum_i\int\chi_i^2|u(\rho_i)|\le C\sqrt{\epsilon_R}$ by (J6) and (W1). Use the supremum bound $C m_R$ at those radii. The remaining displacement from $\rho_i$ to $\sigma_i$ costs $O(s_R)$ in summed squared mass by radial integration and (J6). This last estimate does not multiply $s_R$ by the clipping bound.

For the derivative use the same cut scattered field as in §§2.1–2.2 of the grazing calculation,
\[
 v_i^s=\chi_i(u-p_0),\qquad
 P_i=\partial_r v_i^s-\mathcal T_r v_i^s.
\]
At $S$ the commutator calculation (J9) holds with $S$ in place of $R$, so $\sum_i\|P_i(S)\|_{-1,R}^2=o(1)$. On $[\sigma_i,S]$ the first-order equation now has a **measure** term. In angular pairing with $dr\,d\omega$ it is
\[
           dP_i=-\mathcal T_r P_i\,dr+ f_i^s\,dr+
                          \frac{\chi_i}{Rr}\,d\mu_U,                \tag{W9}
\]
where $f_i^s$ denotes the angular product commutator of (J8). The last term means that the source in physical volume is paired with the indicated factor and the angular test at $\widehat X$. It follows by applying $\partial_r^2+1+r^{-2}\Delta_\omega$ to $(r/R)U$ and converting the volume element. The product commutator is still small in the summed squared mass on the slab, since the first derivatives of the extended totals are ordinary square-integrable derivatives. The Riccati factorization in (W9) applies to each harmonic coefficient in distributions, not just to free regions.

To justify the transfer to $\sigma_i$, use arbitrary finite spherical harmonic tests $h_i$ in angular order one. The scalar transmission factor multiplying the source of an individual coefficient at $r$ in the backward integration is
\[
        B_{i,\ell}(r)=
            \exp\!\left(\int_{\sigma_i}^r \mathcal T_{s,\ell}\,ds\right),
                         \qquad \sigma_i\le r\le S.
\]
It has modulus at most one and derivative bounded by $C(1+\ell/R)$. In the dual pairing apply its adjoint to $h_i$ and extend the resulting test constantly beyond the two endpoints over the radial interval in (W7). Its norm there is at most $C(\sum_i\|h_i\|_{1,R}^2)^{1/2}$. The measure term is thus $o(1)$ times this bound by (W3), (W7) and $1/(Rr)\le C/R^2$. This proves
\[
                     \sum_i\|P_i(\sigma_i)\|_{-1,R}^2=o(1)
\]
by density and the same contraction for the other terms in (W9). The generic choice of radii avoids atoms at the endpoints. This proof needs no estimate of pointwise values of a high-order spherical Poisson kernel.

As in §2.2 of the grazing proof the same outgoing multiplier applied to $\chi_i e^{i\sigma_i\omega_3}$ has leading coefficient $i|\omega_3|$, with error tending to zero in the summed order-minus-one norm. This uses only the incident plane and the cutoff derivatives. Combining with (W8) gives (J10) at the new entries:
\[
 \begin{split}
 V_i(t)&=\chi_i u(\sigma_i-t),\\
 \sum_i\|V_i(0)\|_2^2&=o(1),\qquad
 \sum_i\|V_i'(0)-2i(-\omega_3)\chi_i e^{i\sigma_i\omega_3}\|_{-1,R}^2=o(1).
 \end{split}                                                        \tag{W10}
\]
Zero-extended values are used even when $\sigma_i$ is inside the material on some directions. The estimate is in the indicated angular norm and does not assert pointwise agreement with the incident pressure on such a set.

## 4. Applying the inward comparison

We explain each change needed in §§3–6 of the grazing proof.

1. Take the upper endpoint of inward time to be $H+2$ rather than $D+1$. The normalized fields vanish before that endpoint by the global housing. The energy, stress inequality and compactness of (J11)–(J14) hold on the enlarged interval. For every fixed $\kappa>0$ their integrated squared mass at $t>D+\kappa$ tends to zero. Indeed for $2s_R<\kappa$ these points lie below $\rho_i-D$, and the estimate after (W5) applies. Hence the limiting $M$ vanishes from $D$ onward, **including at $D$** by continuity.
2. The possible presence of material at the starting sphere does not affect (J16). A depth-$t$ angular test obtained from the field at that depth vanishes at every wall in $0\le h\le t$ by the radial order. It is also zero in directions where the starting point was in the solid. The zero-extension equation pairs its surface source with zero, and (W10) controls the entry term. Thus (J15) and the singular comparison (J18)–(J20) still apply, and $\beta_+D<\pi$ forces the limiting mass to be identically zero in inward time for both own solutions.
3. In the outward part $r>\sigma_i$ the only chamber field mass is already $o(1)$ in the weighted squared norm by (W5). With the vanishing inward mass, (J23) applied with the angular weight $\sum_i\chi_i^2$ and a fixed radial cutoff covering the **whole** shell gives (J24). In this test the commutators on the angular cutoff still tend to zero by (J3).
4. Apply (J25) only on the portions $r<\sigma_i$. The left side for each window is the integral over that portion, and the sum tends to zero by the full variation bound just obtained. The bulk terms vanish by the inward mass conclusion. At the entry we must use the derivative of $Z$, rather than simply identify it pointwise with an own derivative inside the envelope. To see that the same entry estimate applies to $Z$, repeat (W9) with the zero-extended $Z$ in place of $U$. Its outgoing part at $S$ is exactly that of the own solutions, its shell energy is bounded by (J6), its source is dominated by (W3), and (W8) follows from $|Z|\le|U_A|$. Hence **(W10) holds also for $Z$**. The incoming pairing in (J25) is therefore bounded away from zero, the required contradiction.

The last step would be invalid if the entry derivative of the deeper solution were identified without proof with that of $Z$ on the buried portion of a window. The repeated source estimate is what permits a reference surface to cross the walls in either direction.

## 5. From a distribution of heights to the fixed-scale obstruction

Suppose (W2) tends to zero along a subsequence for one fixed $s>0$. Work in a smaller angular coordinate square with closure in $P$, with bounded distortion and bounded inverse distortion. On that square the same double-difference integral tends to zero on disks of every fixed physical radius $M$. Here is a direct proof. In the coordinates $x\in\mathbb R^2$ and for $|h|\le M/R$, telescope $o(x+h)-o(x)$ in $N$ equal steps with $N$ fixed so large that each angular step is less than $s/R$. Keep an intermediate square inside $P$ containing all shifted points for large $R$. In each summand translate $x$ by the corresponding multiple of $h/N$ and change $h$ to $h/N$. After normalization by the disk area, each integral is bounded by a fixed multiple depending on $M,s,N$ and the chart of the original small-scale average. There are only $N$ terms. This proves the asserted vanishing for every fixed $M$.

By a diagonal choice it holds for coordinate disks of radius $3m_R/R$ with $m_R\to\infty$ sufficiently slowly and $m_R/R\to0$. This length sequence is used only to select windows and is independent of any later clipping sequence. Tile a still smaller square by coordinate squares of side $m_R/R$, keeping full cells. Use a smooth nonzero cutoff supported strictly in the interior of the unit reference square, rescaled to each full cell. These are disjoint and satisfy (J3). Set $\rho_i$ equal to the average of $o$ in the cell, which belongs to $[R-H,R]$. The integral of $|o-\rho_i|$ over a cell is bounded by the double integral of the difference over that cell divided by its area. The latter, summed over cells, is bounded by a constant times the disk average just shown to vanish, since the diameter of a cell is less than $3m_R/R$. Taking $D=H$ yields (W1), a contradiction. This proves the positive lower limit in (W2). The same argument only needs an arbitrarily small fixed square about a point with the strict angle condition.

Finally, if $\int_{P'}|\nabla_\omega o|\,d\omega=o(R)$, the fundamental theorem along short coordinate segments and averaging give a bound $C_s R^{-1}\int_{P'}|\nabla_\omega o|$ for (W2) on a compactly contained patch. The maximum of the two smooth graphs is Lipschitz at each finite size, so this application of the integral formula is valid. It contradicts (W2).

The result excludes ordinary small-mean oscillation on even one suitable incoming patch, including small-volume tall protrusions which need not be negligible scatterers on an unrelated single wall. It still leaves bounded shells with genuine finite-amplitude variations at physical scale throughout the indicated band, as well as geometries without a fixed physical shell bound. It does not settle the original conjecture.
