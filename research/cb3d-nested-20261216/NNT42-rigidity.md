# NNT42-4. Rigidity of the surviving one-sign windows

Take any positive-slope real record limit of NNT42-3. Then on each fixed compact subset of $\Pi=\{\Re u<1\}$ the $d$ actual roots are eventually separated by a constant $c>0$. On any fixed simply connected bounded disk in $\Pi$ with compact closure, and on compact chains anchored in the growing chart, they are unramified graphs. For a simply connected relatively compact neighborhood joining the disk to that chart, label consistently. Write $s=s_n$, $M=d^{-1}\sum q_i$ and $h=\epsilon k/2$ for the surviving sign. Locally uniformly off the isolated zeros of $Q'$,
\[
  (q_i-q_j)\left(1-\frac{a'}{M'}+\frac1{2h(M-a)}+o(s^{-1})\right)
                  =i\pi n_{ij}/h+o(|n_{ij}|/s),\qquad n_{ij}\ne0
\]
for distinct labels. The integers can depend on scale. In particular $q_i-q_j=i\pi n_{ij}/h+O(|n_{ij}|/s)$ holds even at the critical points of $Q$. The assertions apply as well to a fixed real maximizing normalization in the critical-order proof, before the last diagonal change of scale.

Here are details to avoid assuming unramified continuation at the outset. The positive-real-part chart from NNT42-3 has a growing disk for its one sign by NNT42-2 §3, which treats one sign at a time. On it the roots are simple and (13) of NNT42-1 holds with nonzero integers, so all leading separations are bounded below. Use the arbitrary-order construction (9)–(11) of NNT42-2 along a fixed chain avoiding zeros of $Q'$ to any desired compact set not meeting these zeros. $Q$ itself has strictly signed real part and does not vanish. Replace the symmetric squared-difference sum there by the discriminant
\[
      \mathcal D_r=\prod_{i<j}(T_{h,r}(q_i)-T_{h,r}(q_j))^2,\qquad
      C=\prod_{i<j}(i\pi n_{ij}/h)^2 .
\]
The degree is fixed, $|C|\ge c_d>0$, and the growth bound on the chain is $O_r(s^{d(d-1)})$. On the original growing disk $\mathcal D_r/C=1+O_r(s^{-r-1})$. Choosing $r$ large depending on the fixed chain gives $\mathcal D_r/C=1+o(1/s)$ on the final compact sets by the same finite three-circle argument. By (10) there each corrected separation differs from the original separation by a factor $1+O(1/s)$, with the quotient interpreted by the derivative if the heights coincide. Thus the true discriminant $\mathcal D=\prod_{i<j}(q_i-q_j)^2$ has $\mathcal D/C=1+O(1/s)$ on those sets. Enclose any of the finitely many missing critical points in the target compact set by small circles avoiding all critical points. The same conclusion inside follows by maximum modulus for $\mathcal D/C-1$, using the same starting chart for the constant $C$ in every propagation. In particular no ramification or interval of unresolved crossings can remain. The construction works on an arbitrary fixed compact buffer in $\Pi$.

Now continue the simple roots on a fixed simply connected neighborhood of the chosen paths with compact closure. One can choose finitely many arcs in a tree to join the relevant disks and use a thickened simply connected neighborhood, or first use the discriminant on a single large disk-shaped exhaustion domain inside the half-plane. For each pair propagate
\[
         \frac{T_{h,r}(q_i)-T_{h,r}(q_j)}{i\pi n_{ij}/h}-1
\]
from the original growing disk along the same chains avoiding zeros of $Q'$. Its global bound there is only $O_r(s)$ and its initial bound $O_r(s^{-r-1})$. The result is $o(1/s)$ for sufficiently large fixed $r$. Expand (10) and the weight logarithm as in NNT42-2 §4 to obtain the displayed formula. The coarser $O(1/s)$ relative bound for the uncorrected separation propagates into the critical-point disks by the maximum principle for the now labeled pair. It gives the constant lower separation there also.

As another consequence, if at every sufficiently small Green depth every $x$ has one active height of size at most $\exp(o(\log(1/\delta)))$ uniformly, the entire maximal height and the profile log price are subpower. Otherwise a positive-slope record would force *all* $d$ heights at its real maximizing point to have size comparable to $s_n\ge c e^{p t_n}$ with depth a fixed multiple of $e^{-t_n}$. This contradicts the low label, and (2) of NNT42-2 then applies to the price. Nothing in this conditional implication supplies the low label. The one-sign separation has no comparison with an integer calibration for the other sign in the same half-plane.
