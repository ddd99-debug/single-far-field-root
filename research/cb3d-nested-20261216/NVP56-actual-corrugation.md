# NVP56-7. An arbitrary negative linear term from actual nearby strictly containing obstacles, with each true incident field and its own derivative

This strengthens the probe obstruction NVP56-6 to physical single obstacles. In NVP56-6 the uniform second-derivative bound on the compact truncation refers to $W_n$ itself, not derivatives of $T^2W_n$. Here there are no added probe fields. The operator in every detector is the original $P(T)(\partial_z-ik)$ applied to that obstacle's own total field.

Let $A$ be any legal axial body in the problem and let $c_*>0$ be arbitrary. There are legal axial bodies $A_n$ with $\overline A\subset A_n$ and normal graphs converging in $C^2$ to the original boundary. Each has exactly the prescribed incident wave, with its own true outgoing scattered field. Their full complex far patterns converge to the original pattern in all angular $C^m$ norms. Moreover
\[
 \boxed{\sup_{t\ge0}
      \frac{|\mathscr D_{A_n}(t)-\mathscr D_A(t)+c_*t|}{1+t^3}
                       \longrightarrow 0 .}                          \tag{1}
\]
All cubic coefficients vanish **exactly**, and the part of the right slope on the actual boundary converges to its original value **minus** $c_*$. Interior zero sheets need not be stable for (1), which accordingly uses $1+t^3$ and does not assert convergence of the full slopes at zero. In particular full right slopes can be made arbitrarily negative within any such $C^2$ and smooth far-field neighborhood, because all internal contributions to the right slope are nonpositive by NVP56-3.

If $A$ is strictly inside a second fixed $B$, then $A_n$ can also be kept strictly inside $B$. The assertion is an obstruction to continuous recovery of the linear pressure term even with the exact differential probe and genuine walls. It **does not** assert equality of the far fields of $A_n$ and $A$ or $B$. It yields neither an exact counterexample nor a family of matched deformations.

## 1. A strictly outward physical perturbation

Use a regular positive-radius meridian patch with arclength $s$, a smooth nonnegative cutoff $\chi$ supported there, and outward normal distance $r$ on a fixed collar. Write $q=q_A$, $U=U_A$. In formulas with $\chi$ on all of $\Gamma_A$, the oscillatory summands are zero off the patch. For large integers $n$ use the normal displacement
\[
       \delta_n=k^2 n^{-3}\chi(s)(1+\cos(ns))+n^{-4} .
\]
This is strictly positive and $O(n^{-1})$ in $C^2$. The diffeomorphism $\Phi_n$ of the old exterior onto the new one is $(s,r)\mapsto (s,r+\xi(r)\delta_n(s))$ in the collar, identity elsewhere, with smooth cutoff $\xi=1$ near 0. It extends through the old material by using a two-sided tubular neighborhood. Thus connectedness of the material, complete boundary and own exterior, as well as the two possible axial topologies, are preserved. The oscillations are confined to positive radius, so the construction is smooth also at any poles. The genuine Dirichlet scattering field of the new obstacle is denoted by $U_n$.

On the old exterior put
\[
 Z_n=-q\,\xi(r)\left[k^2 n^{-3}\chi(s)(1+e^{-nr}\cos(ns))+n^{-4}\right]
\]
in the collar and zero beyond it, extending $q$ constantly on normals. We claim that for each fixed sufficiently large truncation
\[
          U_n=U+Z_n+E_n,\qquad
          \|E_n\|_{C^3(\overline{G_{A_n}}\cap\overline{B_R})}=o(1) .    \tag{2}
\]
The remainder is outgoing because the incident plane is the same and $Z_n$ is compactly supported.

Here are details for the changing domain estimate. Fix $0<\gamma<1/2$. The true axial Laplacian on the patch has leading part $\partial_r^2+(1+O(r))\partial_s^2$ and smooth first order terms as in NVP56-6. The $n^2$ oscillatory terms cancel to the factor $O(r)e^{-nr}$. Thus
\[
 \|(\Delta+k^2)Z_n\|_{C^{j,\gamma}}\le C n^{-2+j+\gamma},
                  \qquad j=0,1 .
\]
Indeed pointwise derivatives through order two of the residual are $O(n^{-2+j})$ at order $j$, and interpolation gives the Hölder bounds. The slow terms of $Z_n$ have uniformly $O(n^{-3})$ smooth norms of any fixed order. At $r=\delta_n(s)$,
\[
        U+Z_n=O(\delta_n^2)+
             k^2 n^{-3}\chi q (1-e^{-n\delta_n})\cos(ns).
\]
After pulling back this boundary value to the original wall its $C^{j,\gamma}$ norm is $O(n^{-5+j+\gamma})$ for $j=2,3$. For this statement the Taylor remainder is $\delta_n^2$ times a smooth bounded function of the wall point and $\delta_n$. Derivatives of the displacement of order $j$ cost at most $O(n^{-3+j})$ for $0\le j\le4$. The factor $1-e^{-n\delta_n}$ and derivatives through order four are $O(n^{-2+j})$ at order $j$.

Let $e_n=E_n\circ\Phi_n$. In the fixed domain its equation has the original operator plus a compactly supported $a_n^{ij}\partial_{ij}+b_n^i\partial_i$, where
\[
 \|a_n\|_{C^{1,\gamma}}+\|b_n\|_{C^{0,\gamma}}\le C n^{-1+\gamma},
 \qquad  \|b_n\|_{C^{1,\gamma}}\le C n^\gamma .
\]
Indeed the principal coefficients involve the inverse Jacobian and the first order terms also the second derivatives of the map. The pulled-back forcing retains the previous $C^{0,\gamma}, C^{1,\gamma}$ bounds since the map has uniformly bounded $C^{1,\gamma}$ norm. On this one fixed exterior the outgoing estimate from compact $C^{j,\gamma}$ forcing and $C^{j+2,\gamma}$ Dirichlet trace to local $C^{j+2,\gamma}$ holds for $j=0,1$. It follows by the outgoing volume potential of a bounded Hölder extension, correction of its trace by exterior Dirichlet solution, and fixed-domain Schauder estimates, as in NVP56-6. Take the truncation to contain the supports of the coefficients and forcing. Absorbing the $O(n^{-1+\gamma})$ perturbation first gives
\[
 \|e_n\|_{C^{2,\gamma}}\le C n^{-2+\gamma}.
\]
At the next order absorb the principal term and bound the first-order term by $C n^\gamma \|e_n\|_{C^{2,\gamma}}$. Thus
\[
 \|e_n\|_{C^{3,\gamma}}
       \le C\big(n^{-1+\gamma}+n^{-2+2\gamma}\big)=o(1).
\]
The inverse maps have bounded $C^3$ norms without a Hölder seminorm at order three. This proves (2) in physical coordinates. Outside a fixed surrounding sphere the difference has an outgoing representation by its two traces there, which tend to zero. This proves convergence of all far angular derivatives and uniform far expansions, including the differentiated ones used below. The same argument on spheres arbitrarily close to any fixed enclosing ball gives convergence in the complex angular norm of NVP56-5 for every radius strictly above $\max_{\bar A}|X|$, using a smaller enclosing sphere for the representation.

## 2. The physical third derivative on the actual boundary

Use $v_n=(\partial_z-ik)U_n$, $v=(\partial_z-ik)U$ and $T=-i\partial_z/k$. On the new wall, pulling back just the evaluation points by $\Phi_n$, one has
\[
 \begin{split}
 v_n&=v+o(1),\qquad T v_n=Tv+o(1),\qquad q_{A_n}=q+o(1),\\
 T^2v_n&=T^2v+
       \chi q\,\Re\big[(-\nu_z+i\tau_z)^3 e^{ins}\big]+o(1) .
 \end{split}                                                        \tag{3}
\]
Indeed the only unsuppressed derivative of $Z_n$ comes from three derivatives of $e^{-nr+ins}$ in the axial direction. Its leading coefficient is $n^3(-\nu_z+i\tau_z/(1+r\kappa))^3$ in the normal coordinates. Now $n\delta_n=o(1)$ and $\delta_n\to0$. The factor $-1/k^2$ in $T^2$ gives the stated sign. Lower derivatives of $Z_n$ vanish uniformly. The old normal and tangent satisfy $\nu_z^2+\tau_z^2=1$, so the bracket is a cosine with a smooth additional local phase. This uses the real incident derivative on **each** domain, not an independently chosen outgoing field.

By NVP56-3 the immediate wall term of the detector is $t$ times the integral of $\pi\langle |q_f|K(a_\alpha,b_\alpha,c_\alpha)\rangle_\alpha$. Formula (3), convergence of the surface Jacobian and averaging the fast arclength phase show that the change in its coefficient tends to
\[
 J(\chi)=\pi\int_{\Gamma_A}\left\langle |q_f|
   \left[\left\langle K(a_\alpha,b_\alpha,c_\alpha+\chi q_f\cos\theta)
                   \right\rangle_\theta-K(a_\alpha,b_\alpha,c_\alpha)\right]
                     \right\rangle_\alpha dS .
\]
This is the same function as in NVP56-6. For a nonnegative nonzero cutoff on a patch with $q\ne0$ it satisfies $J(0)=0$ and
$J(L\chi)/L\to -2\int\chi|q|^2dS<0$ as $L\to\infty$. Fix a finite rescaling giving $J=-c_*$ before sending $n\to\infty$.

## 3. Interior sheets, bounded parameters and the remote end

Fix any angle $\alpha$, and let $f_n=\Im(e^{-i\alpha}U_n)$, $f=\Im(e^{-i\alpha}U)$. Extend the absolute values by zero through the respective closed materials. In distributions on all of space,
\[
 (\Delta+k^2)|f_n^0|=
   1_{G_{A_n}}\sigma_{f_n}+|q_{A_n,f}|\,dS_{\Gamma_{A_n}} .         \tag{4}
\]
The open-fluid measure is that of N458, extended by zero. To see the boundary term, integrate on exterior parallel cuts. Where the pressure projection is nonzero the limit of its inward-fluid normal derivative of the absolute value is the absolute pressure. Where the pressure projection vanishes the full gradient tends to zero. Bounded convergence and finite collar mass give (4) with the indicated sign. The corresponding old formula holds as well.

The zero-extended absolute values converge locally uniformly by (2), the small displacements and the zero boundary values. The wall measures converge by (3). Subtracting them in (4) proves vague convergence of the interior measures on all of space, including neighborhoods of the old wall, with uniformly bounded local masses independent of $\alpha$. The limit measure gives zero mass to the old boundary because it is the open-fluid measure extended by zero. For fixed $\alpha$ a shrinking closed collar thus has arbitrarily small upper limiting interior mass on compacts, by comparison with fixed closed collars. This argument makes no assumption of persistence of any interior zero set.

For $t$ bounded, all interior terms of N458 have uniformly bounded support and uniformly bounded continuous weights, using (2) and the uniform third derivative bound. Away from the old boundary the weights converge uniformly on compacts, also if $t_n\to t$, since $Z_n$ and derivatives there tend to zero. The preceding collar argument and vague convergence give convergence of the integrals, first at each $\alpha$ and then by dominated convergence in $\alpha$. Consequently the interior differences tend to zero uniformly on each bounded parameter interval. Only the change $-c_*t$ from the actual wall survives there.

Finally along **any** sequence $t_n\to\infty$ the cubic computation in NVP56-1 applies with uniform errors. The fixed compact contributions are $O(t_n)$ by (4) and the uniform bounds. The remote asymptotic error is $O(t_n^2)$ by the uniform outgoing expansions. In the scaled leading integral one may replace the far coefficients by their limits with error $o(1)$ after division by $t_n^3$, by the Lipschitz positive part and the bounded scaled radial support. The cubic limit is therefore the original one, zero for the six-test detector. This sequential argument and the bounded-parameter convergence prove (1).

The surviving linear shift is compatible with the original pure radiation law and with genuine strict inclusion. It rules out eliminating such a pressure cost solely by a continuity argument based on that law and the normal graph in $C^2$. The argument does not address a discontinuous consequence of exact matching, which remains the essential gap.