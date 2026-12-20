# Does one prescribed plane determine every legal three-dimensional Dirichlet obstacle?

## A flat support patch without periodic scattering assumptions

This author calculation gives a version of the grazing and displacement obstructions near a supporting plane of a large **bounded** pair. The ambient radiation is three-dimensional Sommerfeld radiation throughout. In particular a reflected wave is not inserted in place of a scattered wave. The upper sheets may have arbitrarily fine-scale corrugations.

## 1. Physical hypotheses and claims

Use the original smooth legal materials, complete complex columns and unit-amplitude incident plane as in §1 of [roots-grazing.md](roots-grazing.md). Rotate and rescale to physical frequency one. Here choose coordinates $(x,z)\in\mathbb R^2\times\mathbb R$ with the **support** normal vertical and write the given plane as
\[
                     p=e^{i(\xi\cdot x-\beta z)},\qquad
             \beta>0,\quad |\xi|^2+\beta^2=1 .
\]
Coordinates may be translated, accounting for the one common unimodular plane phase. Let $R\to\infty$, assume the two materials lie in $B_{C R}$ and
\[
              \sup_{A\cup B} z=o(R)\quad\text{or more generally}\quad
                   \big(\sup_{A\cup B}z\big)_+=o(R) .                \tag{Z1}
\]
Assume the true own totals obey
\[
        \int_{G_D\cap B_{(C+5)R}}
                       (|U_D|^2+|\nabla U_D|^2)\,dX\le C'R^3
                                             \qquad(D=A,B).         \tag{Z2}
\]
As in [roots-window.md](roots-window.md), star shape about any internal center suffices by the physical multiplier estimate (152)–(153). No star property is needed in the statement if (Z2) holds.

On a fixed bounded open set $P$ in $y=x/R$, the portions of the two materials for $z>-H-2$ are precisely
\[
               -H-2<z<a(y),\qquad -H-2<z<b(y),
                       \qquad -H\le a,b\le0 ,
\]
with $H$ fixed. The heights may depend on $R$. Assume smooth graphs, transverse where equal, and use $c=\min(a,b)$, $o=\max(a,b)$. Let $0<D\le H$. Each of the following conditions rules out exact equality throughout such a sequence.

1. Let $\beta D<\pi$. Take angular-window analogues $0\le\chi_i\le1$ with disjoint compact supports in a fixed smaller patch of $P$, total $\sum_i\int\chi_i^2\,dy\ge c_*>0$, and
\[
         \max_i\big(R^{-1}\|\nabla_y\chi_i\|_\infty+
                                R^{-2}\|\Delta_y\chi_i\|_\infty\big)=o(1).
\]
Suppose there are real $h_i\in[-H,0]$ with
\[
                \sum_i\int\chi_i^2
                     \big(|o-h_i|+(h_i-D-c)_+\big)\,dy\to0.          \tag{Z3}
\]
When $D=H$ there is no extra inner-sheet condition. In particular a matching sequence with $\beta H<\pi$ requires nonvanishing average oscillation of $o$ at every fixed physical radius on every smaller open patch, in the sense of (W2) of [roots-spikes.md](roots-spikes.md) with planar disks in $y$.
2. On a smaller open patch let $o-c\le D+o(1)$. Suppose the two sorted heights repeat up to $o(1)$ in supremum norm under $y\mapsto y+\tau e/R$, for a fixed horizontal unit vector $e$ and a fixed physical step $\tau>0$. Require
\[
                 \pi^2/D^2+
                  \big(\operatorname{dist}(\tau\xi\cdot e,2\pi\mathbb Z)
                                                     /\tau\big)^2>1 .
                                                                    \tag{Z4}
\]
This includes arbitrary corrugations inside a repeated cell. One can replace the two-sided repeat by the one-sided condition (V1)–(V2) of [roots-order.md](roots-order.md), using the same translations, Euclidean $dy$ and scaled planar gradients. In particular the two permitted directions of the one-sided height controls may differ.

The proof is local to this visible face. Equality in remote bounded common fluid is not assumed. A chamber or envelope introduced below is auxiliary, never a substitute for either legal material.

## 2. The actual outgoing impedance over the patch

Write
\[
    u(y,z)=U(Ry,z),\qquad p_0(y,z)=e^{i(R\xi\cdot y-\beta z)},\qquad
    {\cal L}=\partial_z^2+1+R^{-2}\Delta_y .
\]
Use zero extension for totals. Scaled angular norms in the spherical proofs become planar norms with Fourier multiplier $(1+|\eta|^2/R^2)^{s/2}$ for order $s$, with $\eta$ dual to $y$. The normalized volume measure is $dy\,dz=R^{-2}dX$. Define the plane multiplier
\[
 {\cal T}(\eta)=
    \begin{cases}i\sqrt{1-|\eta|^2/R^2},&|\eta|\le R,\\
             -\sqrt{|\eta|^2/R^2-1},&|\eta|>R .
     \end{cases}
\]
Let $\psi$ be any fixed smooth cutoff compactly supported in $P$. We prove for every fixed $S>0$
\[
               \|(\partial_z-{\cal T})\{\psi(u-p_0)\}(S)\|_{L^2(dy)}
                                                \longrightarrow0 . \tag{Z5}
\]
The uncut scattered field need not have a square-integrable trace on an infinite plane. A calculation using only the cut field avoids that issue.

### 2.1. The sign of vertical frequencies away from the wall

The scattered wave has a free outgoing representation from the compact own source $\mu=(\Delta_X+1)\widetilde U$, supported on the true smooth Dirichlet wall:
\[
     U(X)-p(X)=-\int \frac{e^{i|X-Y|}}{4\pi|X-Y|}\,d\mu(Y)
\]
on the exterior. Indeed the difference of the two representations is an entire outgoing solution. The variation of $\mu$ is $O(R^3)$ by the positive-part proof of (J23) applied to the zero extension of the own total with a cutoff equal to one over the whole material and supported in the ball of (Z2). Cauchy–Schwarz and (Z2) suffice for this polynomial bound.

Fix $0<\delta<1/4$. Take a fixed smooth cutoff $\gamma$ supported inside $(1,3)$, equal to one on $[3/2,2]$. Consider the compact function
\[
          v(y,z)=\gamma(z/(\delta R))\psi(y)(u-p_0)(y,z).
\]
On its support every source point satisfies $z-Y_3\ge\delta R/2$ for large $R$ by (Z1). The phase $|(Ry,z)-Y|$ has vertical derivative at least $b_\delta>0$, uniformly for these points. For all real $\sigma\le b_\delta/2$ the partial Fourier transform of $v$ in $z$ therefore decays faster than any power of $R$ in $L^2(dy\,d\sigma)$, including any fixed number of factors $\sigma$ or derivatives $R^{-1}\nabla_y$. To verify this, set $z=RZ$ and integrate by parts repeatedly in $Z$ in each kernel with phase
\[
                  R\big(|(y,Z)-Y/R|-\sigma Z\big).
\]
The derivative of the expression in parentheses is bounded below by $c_\delta(1+|\sigma|)$ in the indicated region, and the amplitudes and all required derivatives are bounded at fixed $\delta$ after accounting for the radial denominator and the $dz$ factor. Scaled $y$ derivatives retain these bounds. The source costs a fixed polynomial only. Thus one gains any prescribed power of $(R(1+|\sigma|))^{-1}$ before that polynomial, giving the claim by the fixed horizontal support. This step is the use of the true Sommerfeld condition.

### 2.2. Factorization and downward transfer

By (Z2), after scaling volume, the norm of $v$ and its physical first derivatives is $O_\delta(\sqrt R)$. Its source $\mathcal L v$ has norm $O_\delta(R^{-1/2})$ because the cutoffs have physical first derivatives $O_\delta(1/R)$ and the field solves Helmholtz there. On the complete Fourier side
\[
     \mathcal L=(\partial_z+\mathcal T)(\partial_z-\mathcal T).
\]
For $\sigma\ge b_\delta/2$ the first factor has modulus at least $b_\delta/2$ since the imaginary part of $\mathcal T$ is nonnegative. On the other frequencies use §2.1, including the derivative bounds, with $|\mathcal T|\le1+|\eta|/R$. Plancherel yields
\[
                \|(\partial_z-\mathcal T)v\|_{L^2(dy\,dz)}
                                                    =O_\delta(R^{-1/2}).
\]
Hence for some $S_*\in[3\delta R/2,2\delta R]$ the mass norm of
$P=(\partial_z-\mathcal T)\{\psi(u-p_0)\}$ is $O_\delta(R^{-1})$.

From $S_*$ down to the fixed $S$ the field is still free on the support of $\psi$, including the horizontal derivative supports. We have
\[
     \partial_z P=-\mathcal T P+
       R^{-2}\big(2\nabla_y\psi\cdot\nabla_y(u-p_0)
                                       +(\Delta_y\psi)(u-p_0)\big).
\]
The operator in the decreasing-$z$ direction is contractive in angular mass. By (Z2) and Cauchy–Schwarz over length at most $2\delta R$, the integrated mass norm of the displayed source is at most $C\sqrt\delta$, **with $C$ independent of $\delta$**. Thus $\limsup_R\|P(S)\|_2\le C\sqrt\delta$. Sending $\delta$ to zero proves (Z5). We have not used radiation through any material lying below the starting height off the patch.

## 3. Local uniform energy estimates

For $v=\psi u$ consider
\[
        E(z)=\int\big(|v_z|^2+|v|^2-R^{-2}|\nabla_y v|^2\big)\,dy .
\]
On $[-H-2,R]$ its derivative has the nonnegative graph contribution $(1+R^{-2}|\nabla_y a|^2)|v_z|^2\,dy$ at $z=a(y)$ for the corresponding wall, and the term $2\Re\langle v_z,\mathcal L v\rangle$ in the fluid. This is the direct product rule, including the divergence of $2R^{-2}\Re(\bar v_z\nabla_y v)$ and $\nabla_y v=-v_z\nabla_y a$ at the wall. The product source has integrated squared mass $O(1/R)$ in this interval by (Z2). Thus the nonmonotone term has integral of absolute value $O(1)$. The stress starts at zero below the graph and has value at most $C$ somewhere in $[R/2,R]$ by averaging the energy. Hence $|E|\le C$ on any fixed layer containing the walls.

By (Z5) the upper derivative at any fixed $S>0$ is $\mathcal T v(S)$ plus a bounded load: the cut plane itself has bounded scaled order-one trace and bounded derivative in mass. Add the integrated stress weighted by $p_1(z)=z+H+2$ to the real equation tested by $p_1\bar v$, up to this fixed $S$. One obtains
\[
        2\int_{-H-1}^S p_1\|v_z\|_2^2 dz
             \le C+p_1(S)\Re\langle v_z(S),v(S)\rangle
                                            -\tfrac12\|v(S)\|_2^2 .
\]
The additional source pairing is bounded by (Z2) and the source norm just estimated. The right hand side is bounded above by a constant since $\Re\mathcal T\le0$. Integration from the lower zero values and the lower stress bound now give
\[
              \int_{-H-1}^S(\|v_z\|_2^2+\|v\|_{1,R}^2)\,dz\le C_S .
                                                                    \tag{Z6}
\]
Below the local solid collar continue the cut total by zero if a larger auxiliary fixed layer is needed. All smaller windows retain a margin within a patch where $\psi=1$.

## 4. The two-sided mean test

We give the substitutions in the proof of (J5) and (W1) explicitly. All source measures below are still physical. For a family of disjoint cutoffs the commutator (J9) holds in the scaled planar norms. Indeed for $A_R=1-R^{-2}\Delta_y$ use a polynomial in $A_R^{-1}$ as in §2.1 there. The scalar multiplier is now the exact continuous function of $|\eta|^2/R^2$ in that calculation; its weighted tail is unchanged. The same product proof gives square-sum control. The smooth plane test in §2.2 there is simpler here since
\[
  A_R(\chi_i e^{iR\xi\cdot y})=(1+|\xi|^2)\chi_i e^{iR\xi\cdot y}
                                    +e_i,\qquad\sum_i\|e_i\|_2^2=o(1).
\]
Thus $\mathcal T$ on these tests has symbol $i\beta$ with summed order-minus-one error tending to zero. The same is true with the opposite sign of the phase.

Under matching the outward half-lines above the upper sheet on the patch lie in the unbounded common exterior. Define locally $Z$ as the common total there, zero below the upper sheet, and $w=U_A+U_B-2Z$. In the local solid collar extend by zero farther downward for the local calculations. Both fields have the shell energy bound on smaller patches by (Z6) for the actual own solutions. The chamber and pressure relations (W3)–(W4) hold on this patch by the same facewise integrations, since $w$ vanishes on both sheets and agrees with the deeper own field in between. We only test inside the patch. Write $\epsilon_R$ for the quantity in (Z3).

Use the clipping of §2.1 in the spikes calculation in the planar measure $dy$, with $(R/m_R)^2(1+(R/m_R)^2|y-y'|^2)^{-2}$ as the smoothing kernel and a fixed larger patch cutoff on the masses. Its integral and scaled derivative bounds and its lower bound on the unit physical neighborhoods give the same supremum estimates $C m_R$ by the subharmonic lift. The total normalized energy controlling the integral of the masses is (Z6). The weight can be chosen to retain a positive square-sum area, while $b_R=m_R\sqrt{\epsilon_R}\to0$. Thus the clipped mass beyond $h_i$ is $O(b_R^2)$ for $w$ and that below $h_i-D$ is $O(b_R^2)$ for each own field, as in (W5). Here and throughout this section the heights are independent of $y$ within each individual reference plane.

Choose lifted generic entries $s_i=h_i+\lambda_R$ as in §2.1 of the spikes calculation. The Caccioppoli test (W6) uses $\partial_z$ and $R^{-1}\nabla_y$ in place of $\partial_r$ and $r^{-1}\nabla_\omega$; the bounds are identical. So (W7) holds in the slab $s_i<z<S$ with the same summed norm using $dz$. The normalized source in (W9) is now simply $R^{-2}\chi_i\,d\mu_U$ in $dy\,dz$. For the initial error at $S$ first take $\psi=1$ over the supports and use (Z5), then (J9) on the trace of the cut scattered field using (Z6) for its order-one-half bound. The dual transfer for (W7) is the adjoint multiplier of $\exp((z-s_i)\mathcal T)$, with the same contraction and first derivative bound. To apply it to smooth tests one may first restrict their Fourier supports to a bounded set and then use density, with a fixed larger horizontal cutoff where the source estimate is used. This multiplication is bounded in the test norm. The small trace estimate (W8) follows from integration on the vertical lines and (Z3). Thus all three fields $U=U_A,U_B,Z$ have entry data
\[
 V_i(t)=\chi_i U(Ry,s_i-t),\qquad
 \sum_i\|V_i(0)\|^2=o(1),\quad
 \sum_i\|V_i'(0)-2i\beta\chi_i e^{i(R\xi\cdot y-\beta s_i)}
                                               \|_{-1,R}^2=o(1).
\]
The estimate for $Z$ uses its own outer source as in §4 of the spikes calculation and (Z5) above the patch; the entry plane need not be in the common exterior.

For the two own fields (J11)–(J14) hold with $T_R=\sum_i R^{-2}\|\nabla_y V_i\|_2^2$. The stress now has no metric derivative term, so the same sign holds. Use upper inward time $H+2$ and the small mass below $h_i-D$ to conclude $M(D)=0$. The admissible angular test in (J16) is obtained by demodulation by $-i\exp(-i(R\xi\cdot y-\beta s_i))$. Its zero values at every intermediate wall point follow from the same vertical order. Formula (J17) is unchanged. In the gradient lower bound the phase derivative is exactly $R\xi$ with zero second derivative. Thus (J15) holds with $|\xi|^2=1-\beta^2$. The scalar proof (J18)–(J20) gives zero limiting inward mass for both own totals since $\beta D<\pi$. Repeating the source test (J23) on a fixed-width vertical slab and using the small outward mass of $w$ gives
\[
                  R^{-2}\int \sum_i\chi_i^2\,d|\mu_Z|\to0
\]
on the patch. For the final entry pairing in (J25) the physical factor is $R^{-2}$ on the source and the test is $-i\chi_i^2 e^{-i(R\xi\cdot y-\beta s_i)}\lambda(s_i-z)$. Integrate only below $s_i$, using the entry estimate for $Z$. The squared angular area times $2\beta$ is bounded below, while the variation term and the inward bulk terms tend to zero. This contradiction proves the first claim. The disk conclusion follows by exactly the segment telescoping and tiling of §5 in the spikes proof, with the coordinate Jacobian one.

## 5. The physical translation test

For completeness, the substitutions needed for the second claim are independent of (Z3). Assume exact matching and use the two sorted surfaces and their local totals $Y,Z$ as in the displacement proof. All local vertical extensions and lower collar margins are as in §3 here. The right sides from horizontal cutoffs are now $R^{-2}(2\nabla_y\chi\cdot\nabla_y u+(\Delta_y\chi)u)$. Their mass norms on a fixed shell tend to zero by (Z6). The local comparison of §§2–3 of [roots-shift.md](roots-shift.md) applies with
\[
       D_z=(\partial_z,R^{-1}\nabla_y),\qquad
                  \mathcal S_h v(y,z)=v(y,z-h).
\]
The finite-difference energy computation is exactly the same, with no $h/R$ change of metric. In the upper stress proof (U9) replace the spherical degree by the Fourier variable $\eta$ and the multiplier by $\mathcal T$. Then
\[
     |\mathcal T|^2+1-|\eta|^2/R^2
                   =2(1-|\eta|^2/R^2)_+\le2\Im\mathcal T .
\]
There is no approximation at this step. The fixed free-annulus estimates are now fixed free-slab estimates on a slightly smaller angular patch, obtained by interior bounds in unit physical balls from (Z6).

The displaced cut fields are $\chi(y)u(y+\tau e/R,z)$ and $\chi(y)e^{i\tau\xi\cdot e}u(y,z)$. Their incident terms agree **exactly**, and (Z5), localized with an outer angular margin, gives the required impedance error. For the one-sided version use $u_n=\chi_R(y)e^{-in\tau\xi\cdot e}u(y+n\tau e/R,z)$. Each fixed number of steps stays in a larger patch. All estimates (V3)–(V8) hold with the planar clipping kernel and the fixed vertical metric. The shifted scale errors in the limiting forms of §4 there arise only from the cutoff, since translations are isometries and the phase factor is constant. The same consecutive-block projection therefore gives the one-step law, with the same freedom to choose different step signs for the sorted walls. The incoming lower bound (U11) now follows by testing $Z$ up through $S$ with $\zeta(y)e^{-i(\xi\cdot x-\beta z)}$ cut off in the solid below. The outgoing term vanishes in the limit by (Z5) and the transpose multiplier $i\beta$ on the opposite-phase cut test. The incident term equals $-2i\beta\int\zeta\,dy$. Kato gives the same nonzero chamber mass lower bound, including after the clipping in the one-sided proof.

Thus for the localized chamber field $W$ the true translation error in $L^2(dy\,dz)$ tends to zero and the translated Fourier factor is $e^{i\tau\eta\cdot e/R}$. Every band $|\eta\cdot e|/R\le q$ with $q<\operatorname{dist}(\tau\xi\cdot e,2\pi\mathbb Z)/\tau$ has vanishing mass there by the multiplier separation, using the whole Fourier transform. The transverse energy is at least $(q^2-o(1))\|W\|_2^2$. Adding the vertical cost $(\pi^2/D^2-o(1))\|W\|_2^2$ contradicts the chamber energy identity by (Z4). If the radial cost alone is strictly larger than one, no positive $q$ is needed.

In original units replace the physical depth and step in the inequalities by their products with $k$, and preserve the common incident phase as in the spherical proofs. Neither claim covers arbitrary rough profiles across all exposed surfaces, and neither proves or disproves unrestricted CB.
