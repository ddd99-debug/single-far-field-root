# Does one prescribed plane determine every legal three-dimensional Dirichlet obstacle?

## The rest of the walls need not be in the shell

In [roots-grazing.md](roots-grazing.md), [roots-shift.md](roots-shift.md), [roots-order.md](roots-order.md) and [roots-spikes.md](roots-spikes.md) the global spherical housing supplied an exterior impedance at the upper end of a fixed physical layer and a uniform energy estimate in the layer. Here we recover both from a local exposure hypothesis and a physical volume energy bound. The actual outgoing operator must be used before localization. A part of the wall lying at a different radius elsewhere can contribute to a nonlocal incoming test.

## 1. Local statement

Keep the original legal materials, the prescribed $p=e^{id\cdot X}$ of coefficient one in the frequency-one units, the complete own Dirichlet problems and the outgoing condition. No global radial graph is needed in the local statement. With a choice of origin, possibly depending on the size, let $R\to\infty$ and suppose both materials lie inside
\[
                         |X|\le R+o(R).                             \tag{X1}
\]
Assume on a fixed angular patch $P$ and for a fixed $H>0$ that on each ray $\omega\in P$ the part $r>R-H-2$ of each material is exactly
\[
                  R-H-2<r<a(\omega),\qquad
                  R-H-2<r<b(\omega),
\]
respectively, with $R-H\le a,b\le R$. These are smooth graphs, with transverse equalities when present. Angles used in the tests have closures compactly inside $P$, and we can shrink $P$ once to leave margins. There is no required upper bound on the gradients or areas in these patches. Off the specified local collar and ray condition no restriction on topology or on other parts of the graphs is made except for legality, (X1) and
\[
             \int_{B_{3R}\cap G_D} (|U_D|^2+|\nabla_X U_D|^2)\,dX
                          \le C R^3,\qquad D=A,B .                  \tag{X2}
\]
For example (X2) is automatic for smooth materials star-shaped about possibly different centers inside the enclosing ball, using the radial multiplier (152)–(153) about each such center with a larger fixed comparison radius. Only the constant in (X2) changes. In shifting origins the incident phase is accounted for by the same constant of modulus one on both sides.

**Claim.** With (X1)–(X2) and this local hypothesis in place of the global (J1), each of the following conditions still rules out equality of the two true columns along a sequence.

* The incident-angle and window conditions (J2)–(J3) and the two-sided mean deficit (W1), using only windows supported in a fixed smaller patch in $P$. This includes the physical variation consequence (W2) on suitable smaller patches. For (W1) one uses the local radii $a,b$ only.
* The displacement assumptions (U1)–(U2) on an incident window in $P$, or their one-sided replacement (V1)–(V2) with its local depth and phase hypotheses.

In particular these obstructions apply to the original half-turn experiment with arbitrary lobes or voids away from the tested region if the displayed assumptions hold. The proof has no step identifying fields in hidden common fluid.

## 2. A fixed angular commutator in mass norm

Write $u=(r/R)U$ and $p_0=(r/R)e^{ir d\cdot\omega}$ as in the grazing proof, extended by zero in the solid in the case of the total. Use the normalized outgoing multiplier
\[
              \mathcal T_{r,\ell}=(r h_\ell^{(1)}(r))'/
                                                      (r h_\ell^{(1)}(r)).
\]
For every fixed smooth angular cutoff $\psi$ one has
\[
      \epsilon_R=\sup_{R\le r\le 2R}
            \|[\psi,\mathcal T_r]\|_{H^1_R\to L^2(S^2)}
                                               \longrightarrow0 .   \tag{X3}
\]
The scaled angular norms are defined in §2 of the grazing calculation. The small error in (X3) suffices, even with no rate.

To prove (X3) we first show for each fixed integer $j$,
\[
         \sup_{r,\ell:\ \ell+j\ge0}
                 \frac{|\mathcal T_{r,\ell+j}-\mathcal T_{r,\ell}|}
                                             {1+\ell/R}\to0
                          \qquad(R\le r\le 2R).                     \tag{X4}
\]
For bounded $\ell/R$ this follows from (G19)–(G20) in [roots-loaded.md](roots-loaded.md), by taking convergent scaled subsequences. For $\ell/R\to\infty$, recall from (G18)–(G19) that
\[
    \Re\mathcal T_{r,\ell}=-\mathbb E k/r,\qquad
       0<\Im\mathcal T_{r,\ell}\le1
\]
with probabilities proportional to the positive polynomial summands indexed by $0\le k\le\ell$. The ratio of consecutive summands is
\[
            \frac{2k+1}{2k+2}\frac{(\ell-k)(\ell+k+1)}{r^2}.
\]
For each $\delta>0$ these ratios tend uniformly to infinity through $k\le(1-\delta)\ell$. Hence $\mathbb E k/\ell\to1$ by comparison with a geometric series. The two real parts in (X4) are both $-\ell/r+o(\ell/r)$, proving (X4).

For a fixed spherical polynomial $\psi$ its multiplication matrix connects angular degrees only a fixed distance apart. The upper triangle bound follows by polynomial degree, and the lower one by taking the adjoint. For each degree offset the operator norm between mass spaces is bounded by $\|\psi\|_\infty$ by orthogonality of the output degrees. Apply (X4) to these finitely many offsets. Approximate general smooth $\psi$ in $C^1$ by spherical polynomials. Multiplication by the approximation error is small in order zero and one, and $|\mathcal T_{r,\ell}|\le C(1+\ell/R)$. This proves (X3).

## 3. Starting the outgoing transfer above the rest of the walls

Take $\psi$ supported compactly in $P$ and equal to one on a specified slightly smaller patch. Let $S=R+2$. By (X2),
\[
           \int_{R-H-2}^{2R}
               \big(\|u_r\|_2^2+\|u\|_{1,R}^2\big)\,dr\le C R.     \tag{X5}
\]
At a preassigned sphere in the range of the integral one cannot infer an order-one bound for the angular energy. We choose a starting sphere as follows. Take $M_R\to\infty$ with $M_R/R\to0$ so slowly in the second limit that
\[
            R+M_R> \sup_{A\cup B}|X|+3,\qquad
                            \epsilon_R\sqrt{R/M_R}\to0 .
\]
This is possible by (X1) and (X3), for example by taking $M_R/R$ at least the square root of the sum of $\epsilon_R$, the positive fractional excess in (X1), and $1/R$. By averaging (X5) choose $S_R^*\in [R+M_R,R+2M_R]$ where $\|(u-p_0)(S_R^*)\|_{1,R}\le C\sqrt{R/M_R}$, simultaneously for both totals if desired.

On $[S,S_R^*]$ the cut scattered field $v^s=\psi(u-p_0)$ is in the free region on its support. Define
\[
                  P^s=\partial_r v^s-\mathcal T_r v^s .
\]
At $S_R^*$ this is the commutator applied to the true outgoing trace since the whole sphere lies above both materials. Its mass norm tends to zero by (X3). On the path inward, the Riccati identity gives
\[
        (P^s)'=-\mathcal T_r P^s+
           r^{-2}\big(2\nabla_\omega\psi\cdot\nabla_\omega(u-p_0)
                                      +(\Delta_\omega\psi)(u-p_0)\big).
\]
The mass norm integrated in $r$ of the last term is $O(\sqrt{M_R/R})=o(1)$ by (X5). The diagonal transfer is contractive in the decreasing-$r$ direction. Consequently
\[
        \|(\partial_r-\mathcal T_S)\{\psi(u-p_0)\}(S)\|_2=o(1).     \tag{X6}
\]
Here $\mathcal T_S$ is the full sphere multiplier **acting on the cut field**. We never treat the uncut physical solution as freely outgoing at a sphere that may meet other material.

## 4. Uniform energy on the local shell

Write $v=\psi u$, satisfying $\mathcal L v=f$ in its localized fluid region, where $\mathcal L=\partial_r^2+1+r^{-2}\Delta_\omega$ and $f$ is the product commutator applied to $u$. On $[R-H-2,2R]$ its squared integrated mass is at most $C/R$ by (X5). The field is zero below the local graph through the lower end of this interval. The stress
\[
             E_v=\|v_r\|_2^2+\|v\|_2^2-r^{-2}\|\nabla_\omega v\|_2^2
\]
has nonnegative outward jumps and metric term as in §2 of the grazing proof, and its only other derivative term is $2\Re\langle v_r,f\rangle$, with integral of absolute value at most $C$ by (X5). Its value starts at zero below the local graph. By averaging over $3R/2<r<2R$ its value is at most $C$ at some point there. It follows that $-C\le E_v\le C$ up through the fixed neighborhood of $S$.

By (X6) the derivative of $v$ at $S$ is $\mathcal T_S v$ plus an order-one load in angular mass, using the fixed plane and the multiplier bound for its cut trace. Apply the weighted radial identity of §2 of the grazing calculation with $p=r-R+H+2$ starting just below $R-H$. The additional volume term involving $p f\bar v$ is bounded by $C$ by (X5) on this fixed strip. The stress upper bound and $\Re\mathcal T_S\le0$ bound $\int p\|v_r\|_2^2\,dr$ by a constant. Integration from the lower zero values controls mass, and the stress lower bound now controls the integrated angular energy. The same argument works taking the terminal radius to be any fixed $R+C$ with $C>0$, since (X6) works there as well. Thus the localized version of (J6), with all fixed upper margins needed in those proofs, holds:
\[
             \int_{R-H-1}^{R+C}\big(\|v_r\|_2^2+
                      \|v\|_{1,R}^2\big)\,dr\le C_{\psi,H,C}.
                                                                    \tag{X7}
\]
Below this local range we may set $v$ equal to zero in its solid collar and continue it by zero as far inward as any of the auxiliary fixed shell estimates require. All local computations have a free angular margin from the ends of the patch.

## 5. Transferring the arguments

The following details specify the localization in each use of the global housing.

* For (J8)–(J10) and (W7)–(W10), cut the scattered field first by the fixed $\psi$ and use (X6) at $S$. For the moving angular windows supported where $\psi=1$ the initial commutator is (J9) applied to $\psi(u-p_0)$ at $S$. This trace has bounded order one-half by (X7) on a slightly larger strip. The extra error is the $o(1)$ remainder of (X6) multiplied by the disjoint cutoffs, with bounded square-sum norm. Within the fixed slab the commutator sources now use (X7) on a larger angular patch. Any inward test extended past the local collar encounters the continued zero fields there, not the remote parts of the actual materials.
* In the clipping of §6.1 of the grazing proof and §2 of the spikes calculation, insert the fixed outer angular cutoff in the square masses defining $G_R$. Their angular integrals are bounded by (X7). The physical unit balls on the smaller windows lie in the portion where this cutoff is one, with the artificial inward extension only in the solid. The subharmonic argument and the derivative estimates are unchanged. One may extend the cut fields by zero below the solid collar before constructing these masses.
* Under matching, the radial segments from the outer local sheet toward infinity lie entirely in the unbounded common component, so the two traces agree there by Rellich uniqueness and continuation. Define $Z,Y,w$ there and down to the local solid collar as in §3 of the shift proof. The zero extensions below that collar give the local fields in a larger fixed radial strip. The gluing and Kato source inequalities hold for tests supported inside this patch. No assumption about any other common component has been made. In the inward comparison all the local wall endpoints have the correct radial order. The two-sided mean condition therefore gives the contradiction of §4 of the spikes proof. The same local argument proves the variation conclusion (W2) when its angular band condition holds.
* For the displacement argument, $Y,Z$ are the common total above the upper local walls, so (X6) and its rotated version provide the same cut outgoing condition there. Use nested angular cutoffs to leave margins for every fixed number of rotations. The interior derivative estimates about $S$ and the normalized energy bounds come from (X7). In (U3) the impedance error from (X6) multiplies the final bounded cutoff, with the remaining commutator treated as in the first item. For the local comparison in §§2–4 of the shift and order proofs, the graph may be continued outside the support by a Lipschitz interpolation to a constant with a margin. The functions are then already zero outside their angular support. A further inward extension by zero is legitimate on the solid collar. These auxiliary continuations supply weak local test spaces only. No scattering data are assigned to the artificial continuations.
* In (U11) integrate with the test supported strictly inside the patch and zero below the solid collar, equal to the indicated plane times the angular cutoff through the local fluid up to $S$. The lower radial transition lies inside the local solid, so all volume terms from that transition vanish. At $S$ use (X6) with $\psi=1$ in the support of the angular test and its derivatives. The bilinear cancellation uses $\mathcal T_S$ on the angularly cut outgoing part and its order-one trace bound by (X7) and free-annulus interior estimates. This gives (U11) on the local patch and hence the mass lower bound, including the use of the lower bound in the clipping for (V2).

This proves the local claim, including the one-sided variant. Conditions (X1) and (X2) are relevant for this argument. A remote reflector projecting substantially beyond the reference sphere could generate incoming contributions on a macroscopic inward path. The transfer above does not discard such contributions when the path has size comparable to $R$. The result does not determine arbitrary legal materials.
