# F. A cross-wall Gram test on the true traces

Research calculations, without separate independent verification. This is a test of a possible strict inequality, including a check of which part of the pressure ordering survives. Use k, the shell and E as in the rank theorem. In a match E is the real span of the actual total's two components. For a real v in E put $f_v=b_A\gamma_Av$ and $g_v=b_B\gamma_Bv$. Use the outgoing Dirichlet maps $\mathcal F_D$ to the $e^{ikr}/r$ amplitude, and let $T$ take the outgoing exterior A solution with specified trace to its Dirichlet trace on B. Use complex inner products conjugate-linear in the first entry.

## Current transferred by the two actual scattering operators

For arbitrary real smooth r on A and any real shell mode v, Green's second identity in the shell gives
\[
 \int_{\Gamma_B}\gamma_B v\,Tr=\int_{\Gamma_A}\gamma_A v\,r .
\]
In particular the real part of T transfers the moments of both columns automatically and the imaginary part annihilates those moments. This includes all shell modes regardless of whether they represent the incident plane. Using only this transfer to compare ordered pressure curves loses the physical distinction. The actual outgoing map also gives
$\mathcal F_A=\mathcal F_B T,\ k\mathcal F_D^*\mathcal F_D=R_D$.
The latter follows by complex flux and polarization, since the outgoing DtN map is bilinearly symmetric.

Define
\[
 \delta_v=\mathcal F_A f_v-\mathcal F_B g_v,
 \qquad M(v,w)=\langle \delta_v,\delta_w\rangle,\qquad
 N=\Re M,\quad H=\Im M
\]
on the real E. The two unmixed terms are real. Hence with $T_I$ the imaginary part of T on real data,
\[
 k H(v,w)=
 \langle R_B g_w,T_I f_v\rangle_{\mathbb R}
 -\langle R_B g_v,T_I f_w\rangle_{\mathbb R}.
\]
Indeed expand $kM=\langle T f_v-g_v,R_B(T f_w-g_w)\rangle$ and use reality of $\langle f_v,R_A f_w\rangle$. Thus the mixed imaginary pairing is measurable from the two actual exterior response operators. It is not either of the separate axial powers.

In a true match, with $u=v+iw$ the physical total in the shell, the outgoing derivative $(\partial_z-ik)U_D$ has trace $b_D q_D$ and the same far field on both sides. This gives $\delta_w=i\delta_v$. Moreover $\delta_y\ne0$ for every nonzero real $y\in E$. Indeed if it vanished the outgoing solution with real trace $f_y$ on A would have real trace $g_y$ on B, by Rellich and continuation. Its imaginary part would be a real shell mode. In a match every such mode extends as a real projection of the actual A total, and no nonzero projection can decay on the remote axis. The imaginary part of the outgoing solution decays and agrees throughout the exterior by continuation, so it must vanish. Real outgoing uniqueness then forces $f_y=0$, and $b_A\ne0$ on a polar patch implies $y=0$ by Cauchy uniqueness.

Consequently in **any** ordered real basis of E a match requires
\[
 N>0,\qquad H_{12}^2=\det N .
\]
In the ordered physical basis $H(v,w)=\|\delta_v\|^2>0$. In an arbitrarily chosen ordered basis the relative signs of this H and the oriented pressure determinants transform by the same basis determinant. The equalities here are the equality case of complex Cauchy–Schwarz. To obtain a contradiction by this route one needs strictness whenever N is positive definite, or a further incompatible orientation constraint. Real independence alone cannot yield that strictness.

## Where the relative phase is lost

The kernel $B(t,s)$ of $R_B T_I$ from the A wall to the B wall is real and smooth. In the physical basis the mixed expression is
\[
 k H(v,w)=\int_{\Gamma_A\times\Gamma_B} b_A(s)b_B(t) B(t,s)
 \big\{h_A(s)g_B^0(t)-g_A^0(s)h_B(t)\big\}\,dS_s dS_t ,
\]
where $h_D=\gamma_Dv$ and $g_D^0=\gamma_D w$. Unlike the same-wall determinant on a short arc, this cross determinant involves
$\sin(\arg q_B(t)-\arg q_A(s))$. Absence of negative proportionality does not exclude equal directions. In fact the abstract directions $\theta_A(s)=s/2$ and $\theta_B(t)=-t/2$ for $-1\le s,t\le1$ have strict opposite order and disjoint arcs after changing the sign on B. They complete to a single turn by two nonempty intervening arcs, yet their cross determinant has both signs.

There is also no general sign of the unweighted transfer kernel over all physical bodies. For concentric spheres of radii $a_0<b_0$ the real constant input on the inner sphere has $T_I1=(a_0/b_0)\sin k(b_0-a_0)$, and $R_B1=k$. The mean changes sign with the separation. A related exact calculation shows that even the mixed form need not have a given sign on arbitrary real input columns. Use as the only nonzero inputs $f_v=1$ and $g_w=1$. The same signed mean gives $kH(v,w)$ up to the positive area factor on B. These independent traces are not shell traces. In the opposite direction, with the same assignments and $k(b_0-a_0)$ an odd multiple of $\pi/2$, the two complex far differences are nonzero pure imaginary multiples of one another. Thus N is positive definite on the two input columns while $H_{12}^2=\det N$. This follows also from the constant-data far amplitude $R e^{-ikR}$ on a sphere of radius R. These examples use actual outgoing operators, not a legal matched pair. They invalidate deriving strictness just from radiation positivity and real independence.

The first remaining gap is strictness or a sign contradiction on the **specific** input pairs $f_v=b_A\gamma_Av,\ g_v=b_B\gamma_Bv$ from the same entire axial eigenspace. This is again the missing sign for an ordered pressure determinant integrated against a physical kernel. Neither the abstract arc example nor the free choice of trace data can be substituted for these pairs. No assertion about existence of rank two follows.
