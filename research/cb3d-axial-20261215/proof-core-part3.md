### 6. Regularity across a subinterval is forced

We work with just the first obstacle. For each of a large fixed finite number of distinct heights \(t_i\in(-1,1)\), use the horizontal arm from \(q=1/2\) to the left up to the first closed own material, or up to the axis if it comes first. All but the endpoint lie in the own fluid. The maximum of \(|f_1|\) on each arm is finite for each index. After subselection, for each marked height these maxima are either bounded or tend to infinity.

Only a uniformly bounded number can tend to infinity, independently of how many heights were marked. Otherwise choose \(T_n\to\infty\) so that on each of the diverging arms \(|f_1|\) reaches \(2T_n\). Truncate at the first such point. At the outer line the field and scaled first derivatives are bounded by local convergence in (3). By Section 4, for a sufficiently large group we have as many of these truncated arms as needed terminating with the same sign in one component of \(\{\sigma f_1>T_n\}\). Apply the tree construction there, retruncating as in Section 5, and choose a small fluid face. The constants deciding the required number of arms are independent of their separations. The minimum separation for the finite set chosen is positive.

Take \(g=\sigma f_1/T_n\). On the arms \(|g|\le2\), on the tree \(g>1\), and the outer data satisfy (7). At every fixed \(0<l<1/2\), the entire central slab \(l\le r\le1/2\) between the arms is eventually free and \(g\to0\) uniformly there by (3) and local convergence. It cannot meet the tree and is on the selected face side (away from the arms). Thus the fixed-\(q\) contradiction following (8) applies. This proves the asserted uniform count.

Start therefore with enough fixed heights to leave as many bounded arms as needed. On these \(|u_1|\le C h\) all along the arm with one constant after subselection. Either two reach the axis, or as many as needed end at positive radius on the closed material, passing to a subsequence to fix types. In the first case take the rectangle between the two arms and the axis, using the full rotated cylinder in space. In the second case use the material tree of Section 5 to select a bounded face between two consecutive starts with small physical volume. The arms are retained to first contact with the material. There is no need to remove material from the face except when solving in its fluid part. For the cylinder case its volume is small by taking \(s_{\max}\) small at the outset. The selected indices can be fixed by subselection. In either case the open strip
\[
              e_n<r<1/2,\qquad t_i<t<t_j
\]
is in the selected region, since the material tree cannot meet the strip and the strip is on the left side of the chosen vertical interval.

We need a better comparison here than \(O(h)\). Let \(x_i,x_j\) be the two physical axis points at the heights of these arms. On the rotated region's fluid boundary,
\[
      |u_1(x)|\le C\Psi(x),\qquad
      \Psi(x)=1+s/|x-x_i|+s/|x-x_j|.                              \tag{9}
\]
Indeed the logarithm along either arm is bounded by \(C(1+1/r)\), the outer segment is bounded and material traces are zero. In the full cylinder any interior free axis is filled and has no boundary condition. Both poles of \(\Psi\) are outside the open region or on its boundary. For the face case this follows from positive radius of its compact closure. For the fluid portion \(\Omega\) of volume at most \(V\), set \(M=\sup_\Omega|u_1|/\Psi\), finite for each index. Comparing both signs with the harmonic majorant in (9) plus the Newton potential of \(k^2|u_1|{\bf1}_\Omega\) gives
\[
 M\le C+C'k^2 M(V^{2/3}+s V^{1/3}).
\]
In fact \(\int_\Omega |x-y|^{-2}\,dy\le C V^{1/3}\) by splitting at radius \(V^{1/3}\), hence the mixed product of two inverse distances is controlled by Cauchy–Schwarz. Boundary poles can be excised and the radii taken to zero for each individual problem. Choose the fixed volume threshold to absorb the last term, possible since \(s\le s_{\max}\). Thus (9) holds inside with a uniform enlarged constant.

It follows that \(v\) is bounded in a punctured cylinder over a shorter open interval strictly between the two heights. It extends as a regular solution across the axis there. For detail, use a radial cutoff zero for \(r<\epsilon^2\), one for \(r>\epsilon\), linear in \(\log r\) between. Its gradient has squared three-dimensional integral \(O(1/|\log\epsilon|)\) on a bounded window. The local Caccioppoli inequality with this cutoff and a fixed compact cutoff gives locally finite gradient energy by boundedness. Testing the distributional first derivatives and the equation through the cutoff now removes the axis by Cauchy–Schwarz. Interior elliptic regularity yields the asserted smooth analytic solution. It is nontrivial there by connectedness of the original punctured cylinder and continuation. The axial trace cannot vanish identically on an interval. The even radial Taylor expansion of a smooth analytic rotational solution has coefficients satisfying
\[
                4(m+1)^2 v_{m+1}=-(\partial_t^2+(ks_*)^2)v_m .
\]
Identically zero \(v_0\) would kill all coefficients. We have thus proved the requisite axial regularity on a subinterval without assuming it.

### 7. The physical two-wall contradiction

Shrink to a fixed closed interval \(I\subset(-1,1)\) of positive length on which, reversing the common real sign if necessary, \(v(0,t)>0\). For fixed small \(q>0\) the scaled common functions and derivatives converge on that line. In the limit, as \(q\downarrow0\),
\[
       f(q,t)\to0,\qquad
       q(h_n\partial_r u-u\partial_r h_n)\ \longrightarrow\ v(0,t)
\]
in the iterated sense (first take the subsequential limit in \(n\), then \(q\downarrow0\)). This is uniform on \(I\) by Section 4 and regularity just proved. A diagonal subsequence gives \(q_n\downarrow0,\ e_n<q_n\) with
\[
           |f|\le 1/2,\qquad 0<c\le \lambda=A_n\partial_r f\le C       \tag{10}
\]
on \(r=q_n,\ t\in I\). The crossing in (3) persists inside \(0<r<q_n\) across \(I\).

We detail the two physical flows since an incorrect identification in a hidden fluid would change the problem. For each label separately, starting at \(y=(q_n,t)\), follow
\[
 \dot X=-\nabla f_j/|\nabla f_j|^2,\qquad f_j(X(\xi))=f(y)-\xi
\]
in its own open fluid inside \(Q_n=(0,q_n)\times\operatorname{int} I\). Stop at \(-3\), a critical point, the axis, an own wall or exit from the rectangle. By (10) entry is strict and return through the open right segment impossible. Up to stopping, trajectories of one label do not meet, by uniqueness and that entry condition. The flow map from \((t,\xi)\) has absolute Jacobian \(\lambda(y)/(A_n(X)|\nabla f_j(X)|^2)\), since (6) means the vector field preserves the area weight \(A_n|\nabla f_j|^2\) and the initial transverse factor is \(\partial_r f_j/|\nabla f_j|^2\). Cauchy–Schwarz in time (at most four units) and change of variables imply for scaled lengths
\[
              \int_I \lambda(y)\ell_j(t)^2\,dt
                  \le 4\iint_{Q_n}A_n^{-1}\,dr\,dt=o(1).            \tag{11}
\]
One may exhaust the open domain of smooth flow before stopping. Almost every path has finite length and therefore an endpoint, with continuation possible unless a stopping event occurs.

The set of entering parameters ending at an interior critical point is null. On small disks (6) gives a local stream function with gradient the quarter-turn of \(A_n\nabla f_j\), constant on these trajectories. Its critical values have measure zero by Sard. In a smooth flow chart at fixed time the derivative of that stream value in \(t\) has modulus \(\lambda(y)>0\) by the Jacobian. Use countably many disks and rational times on final portions to conclude. The same argument for a single value excludes termination at any prescribed interior point or prescribed smooth own wall point of positive radius. In the latter case integrate the stream form in a small flattened one-sided chart with continuous extension to the point. In particular discard the finitely many simultaneous exposed contacts for either label. These null sets can depend on \(n\).

On a fixed smaller interval, outside sets of length tending to zero, both lengths are uniformly \(o(1)\) by (10)–(11). Thus no horizontal end is reached. For every remaining start at least one label reaches \(-3\). Indeed the flows agree while in \(E_n\). A path going to the axis while staying in \(E_n\) up to the endpoint is impossible since a left-right crossing meets the given bottom-top crossing in \(K_n\) by planar separation. This holds for continuous crossings as well, by compact disjoint approximation by polygonal crossings if they missed. Any first departure before the target takes place on \(\partial E_n\), where the common trace is zero. Outside the discarded cases exactly one wall is present and the other label is in its open fluid. That trajectory continues past zero, after which its strictly negative value forbids an own wall or an axis endpoint. If no such departure occurs before the target, both flows reach the target. This is the step using a second genuine physical wall.

Select a sufficiently large but fixed number of mutually separated small height intervals in the smaller interval. In each choose a start satisfying the conclusions above. At \(-3\) we have, by Section 4 with \(T=1\), only a bounded number of components of \(\{-f_j>1\}\) available for the two labels together. The common sign reversal if used is handled by choosing the corresponding box ends. We get as many starts as required with one label and one component by pigeonholing. Join their endpoints by a tree in that component and truncate as in Section 5. The tree misses the selected vertical segment by (10). The arms are simple, disjoint, entirely in this label's own fluid and stay within \(o(1)\) of the respective starting heights. Keep a small bounded face free of that label's material.

For \(g=-f_j\) on this face all conditions of (7) hold by monotone descent along the arms and (10). Their initial separations have a fixed positive lower bound. But now \(q=q_n\to0\), contradicting (8). This proves (1).

Throughout the proof the only measured input was the prescribed coefficient-one plane. The real scaling estimates apply to its actual totals, without varying the incident data or requiring a continuation across an own wall. The argument excludes a stated class of actual pairs. For a general pair no such gap in the meridian projection of \(K\) has been proved.

