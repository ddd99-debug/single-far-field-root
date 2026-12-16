# NRM55-6. Wall-pressure disks of actually attained targets and the cost of each omitted component

Let $w=\bar p U$ in the true shell, $b_D=\bar p q_D$ on each complete wall, and write $a_\pm,b_\pm$ for the lowest and highest $z$ values of the **bodies** $A,B$, respectively. Thus $b_-<a_-\le a_+<b_+$. To avoid ambiguity $b_D(X)$ with a body subscript always denotes the complex pressure, not a height. Put $E_{D,-},E_{D,+}$ for the full minimizing and maximizing wall sets. At points of those sets define the two types of closed disks
\[
 \begin{split}
 K_{D,-}(X)&=\{\eta:|\eta-i b_D(X)/(2k)|\le |b_D(X)|/(2k)\},\\
 K_{D,+}(X)&=\{\eta:|\eta+i b_D(X)/(2k)|\le |b_D(X)|/(2k)\}.
 \end{split}
\]
Their open versions are given by strict inequality, so they are empty if the pressure vanishes. Use
\[
   C_\pm=\bigcup_{X\in E_{B,\pm}}K_{B,\pm}(X),\qquad
   O_\pm=\bigcap_{X\in E_{A,\pm}}\operatorname{int}K_{A,\pm}(X).
\]
Every nonzero value in
\[
              (C_-\cap C_+)\ \cup\ (C_-\setminus O_-)
                                 \ \cup\ (C_+\setminus O_+)          \tag{1}
\]
is attained by $w$ in the **open** physical shell. In particular if the actual incident coefficient 1 lies in (1) then $H=U-p$ must have a genuine compact zero in the shell. The formula uses the actual complex pressures even if there are several height extrema, pressure zeros, or poles. It is not a conclusion that such zeros are impossible.

More precisely, for $\eta\ne0$ omitted by $w$ there is a single integer $n_\eta$, locally constant on the omitted set. It satisfies
\[
 \begin{split}
  D_\Omega(\eta)&=2\pi n_\eta\,\Im(\bar\eta F(d)),\qquad
     |D_\Omega(\eta)|<k^2\int_\Omega |U|^2\,d^3X,\\
 \eta\in C_- &\ \Longrightarrow\
        2\pi n_\eta>k(a_--b_-),\qquad \eta\in O_-,\\
 \eta\in C_+ &\ \Longrightarrow\
        2\pi n_\eta<-k(b_+-a_+),\qquad \eta\in O_+ .                 \tag{2}
 \end{split}
\]
All of $C_-\cup C_+$ belongs to the complement of the unbounded omitted component. In particular $|q_B(X)|\le k\max_{\overline\Omega}|U|$ at every indicated extremum, as the farthest point of each disk has modulus $|q_B(X)|/k$. The inequalities follow for the given pure illumination and the actual shell. On the shell alone the same argument also applies to the real mixed experiment with the corresponding complex flux, so (1) by itself is not a purity detector.

## 1. The omitted target has a true lift in both topologies

Set $H_\eta=U-\eta p$, $s_\eta=w-\eta$, $h_\eta=|H_\eta|$ and $j_\eta=\Im(\overline{H_\eta}\nabla H_\eta)$. These are test combinations on the known shell, with no incoming boundary condition asserted for $H_\eta$ when $\eta\ne1$. If the target is omitted, the field is bounded away from zero on the closed shell since its wall value in $s_\eta$ is $-\eta$. The real vector field $\Im(\nabla s_\eta/s_\eta)$ is curl-free and has zero tangential component on both walls. Extending it by zero through the two complementary regions gives a distributionally curl-free bounded compact field in $\mathbb R^3$: the boundary terms in the curl integration by parts vanish by that tangential condition. Mollify on all of $\mathbb R^3$. The resulting smooth curl-free fields have zero integrals on closed paths, and convergence is uniform on each compact path in the open shell. Thus the phase of $s_\eta$ has a genuine real lift $\psi_\eta$ there, smooth through both collars. This argument does not assume simple connectivity. The shell is connected: a path inside $B$ crossing the inner obstacle can have the part between its first and last contacts with a small inner collar replaced through that connected fluid collar of the complete inner boundary.

On each connected wall $\psi_\eta=\arg(-\eta)+2\pi n_D$ with a common initial argument. Set $n_\eta=n_B-n_A$. This is the winding of the image of any path from the inner to the outer wall about $\eta$, with its endpoints mapped to zero. This proves both local constancy and vanishing in the unbounded component. The lifted $\phi_\eta=kz+\psi_\eta$ solves $\operatorname{div}(h_\eta^2\nabla\phi_\eta)=0$ throughout the shell. It is nonconstant since its boundary values vary with $z$.

## 2. The four extremal signs

On either wall the flux in the outward direction of its own material has the exact expression
\[
             j_\eta\cdot\nu_D
             =k|\eta|^2(\nu_D)_z-\Im(\bar\eta b_D).
\]
Its lowest-point value is nonnegative precisely on $K_{D,-}(X)$. Its highest-point value is nonpositive precisely on $K_{D,+}(X)$. The strict conditions correspond to the open disks. At the respective extrema the outward normal of the material is $-d$ or $d$ by smoothness and the supporting horizontal plane, including at axis points.

If $2\pi n_\eta\le k(a_--b_-)$, the minimum of $\phi_\eta$ is attained at **all** of $E_{B,-}$. The strong minimum principle and Hopf lemma imply $j_\eta\cdot\nu_B<0$ at every such point. Thus an omitted $\eta$ in $C_-$ must satisfy the strict reverse inequality, putting the minimum at every point of $E_{A,-}$. The normal from the shell is now $-\nu_A$, so $j_\eta\cdot\nu_A>0$ at every one of those points. This is exactly $\eta\in O_-$. At the upper end, if $2\pi n_\eta\ge-k(b_+-a_+)$ then the maximum is on $E_{B,+}$ with strictly positive outward flux from $B$. Thus omission in $C_+$ requires the strict reverse bound and places the maximum on $E_{A,+}$ with strictly negative flux in the material-outward normal. These are (2), including exclusion of equality in the height bounds. The two implications cannot hold at once, proving (1).

## 3. Exact cost of a lifted component

The general identity off zero is
\[
 \tfrac12|\nabla w|^2-|\nabla h_\eta|^2
      =j_\eta\cdot\nabla\psi_\eta-\tfrac14\Delta h_\eta^2 .
\]
Its divergence term cancels between the two complete traces since $\partial_{\nu_D}h_\eta^2=-2\Re(\bar\eta b_D)$ and the two complex pressure integrals coincide. The flux of $j_\eta$ through either wall with its material-outward normal is $\Im(\bar\eta F(d))$, including the vanishing integral of the axial normal. Integrating by parts gives the first identity in (2). Also $\frac12\int_\Omega|\nabla w|^2=k^2\int_\Omega |U|^2$ as in NRM55-5. Since $|\nabla h_\eta|\le|\nabla w|$ the asserted estimate follows up to strictness.

A constant $h_\eta$ on the shell would give a constant modulus for $H_\eta$ on $G_A$ by analytic continuation. Its lifted phase locally then has $|\nabla\phi_\eta|^2=k^2$ and $\Delta\phi_\eta=0$. Differentiating the constant gradient norm twice gives zero Hessian by the Euclidean harmonic identity. Hence $H_\eta$ locally, and thus globally in the connected exterior, is a plane times a constant. Its trace equals $-\eta p$ on the wall. The difference of the two linear phases must be constant along the whole connected wall modulo $2\pi$, hence constant as a real linear function there, forcing equal directions since a bounded solid cannot have a full planar wall. Then $U=0$ identically, impossible. At the opposite endpoint equality of the two gradient magnitudes would give a constant phase of $s_\eta$ on a ball. The demodulated equation $\Delta s_\eta+2ik\partial_z s_\eta=0$ gives $\partial_z s_\eta=0$ there, hence throughout $G_A$. This is impossible since $w$ is zero on the wall and tends to 1 far away; for example a complete vertical line beyond the body would have $w\equiv1$, and the same holds on the whole open exterior vertical cylinder, contradicting continuation. This proves strictness.