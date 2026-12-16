# NVP56-6. The full six-test curve admits arbitrary extra negative linear terms under vanishing smooth axial velocity probes

This is a failure mechanism for a prospective continuity argument. The incident field of the original $U$ is fixed, and $f,g$ throughout are its actual quadratures. For an outgoing axial probe $V$ replace $v$ by $V$ only inside $P(T)v$ in NVP56-1 and write $\mathscr D_D[V](t)$ for the resulting six-test detector. Thus the original probe $v=(\partial_z-ik)U$ is not changed in the physical experiment. The detector can also be evaluated at nearby outgoing probes. Formula (2) of NVP56-1 holds there with $A$ the outgoing amplitude of $V$ and $B=0$, by the same calculation. The cubic coefficient of every such six-test curve is exactly zero.

Fix any regular positive-radius patch of $A$ and any $c_*>0$. There are smooth real axial speeds $\psi_n$ supported in that patch and outgoing fields $W_n$ having Dirichlet data $-\psi_n q_A$ such that
\[
 \|\psi_n\|_{C^1}\to0,\qquad \sup_n\|\psi_n\|_{C^2}<\infty,\qquad
 \|W_n\|_{C^1(\overline{G_A})}\to0,
 \qquad V_n=v+W_n .
\]
All far patterns $P(T)W_n$ for the six polynomials tend to zero faster than any inverse power of $n$ in the exponentially weighted entire norm of NVP56-5. Nevertheless
\[
 \boxed{\sup_{t>0}
 \frac{|\mathscr D_A[V_n](t)-\mathscr D_A[v](t)+c_*t|}
      {t+t^3}\longrightarrow0.}                                   \tag{1}
\]
On an actual strict match, write $\mathscr D_\Delta[V]=\mathscr D_A[V]-\mathscr D_B[V]$. The probes on the exterior of $B$ are the restrictions, with no second boundary condition imposed on them. Then
\[
 \boxed{\sup_{t>0}
 \frac{|\mathscr D_\Delta[V_n](t)-\mathscr D_\Delta[v](t)+c_*t|}
      {t}\longrightarrow0.}                                        \tag{2}
\]
In particular this type of negative linear term in the six-test curve does not force a nonzero incoming branch even in a limit preserving all far amplitudes of the probes. The result holds in both axial topologies.

## 1. A real boundary layer with a surviving second derivative

On a small patch use meridian arclength $s$, outward normal distance $r$, normal $\nu$ and unit tangent $\tau$. For a smooth nonnegative $\chi$ compactly supported there set
\[
  \psi_n=k^2n^{-2}\chi(s)\cos(ns),\qquad
  Z_n=-k^2n^{-2}\chi(s)q_A(s)\cos(ns)e^{-nr}\xi(r)
\]
in a fixed exterior collar with smooth cutoff $\xi=1$ near 0, and extend $Z_n$ by zero outside. Its trace is the desired datum. In these coordinates the true axial Laplacian has the form
\[
 \partial_r^2+(1+O(r))\partial_s^2+B(s,r)\partial_r+C(s,r)\partial_s ,
\]
with smooth coefficients. This follows from the metric $dr^2+(1+r\kappa)^2ds^2+\rho(s,r)^2 d\varphi^2$ with the normal convention of NVP56-3. The term from the azimuthal factor is included in $B,C$ and the collar stays at positive radius. The leading $n^2$ derivatives cancel. The residual $(\Delta+k^2)Z_n$ is $O(n^{-1})$ uniformly, with first derivative $O(1)$, since $r e^{-nr}=O(n^{-1})$. Its $C^{0,\gamma}$ norm is $O(n^{-1+\gamma})$ for each $0<\gamma<1$.

Thus $W_n-Z_n=o(1)$ in $C^2$ on every fixed compact exterior truncation including the wall. Here one uses the bounded outgoing solution operator for compact $C^{0,\gamma}$ forcing and zero Dirichlet data into local $C^{2,\gamma}$. One may first extend the forcing across the fixed collar by a bounded Hölder extension, apply the outgoing volume potential, and correct its wall trace by the smooth exterior Dirichlet operator. Interior and boundary Schauder estimates give the stated fixed-domain bound. No eigenvalue nonresonance in the bounded material or in the shell is needed. The $C^1$ smallness on the unbounded part follows from the outgoing representation on a fixed surrounding sphere. Direct differentiation of $Z_n$ gives
\[
  W_n,TW_n=o(1),\qquad
  T^2W_n|_{\Gamma_A}=
    \chi q_A\big[(\nu_z^2-\tau_z^2)\cos(ns)+2\nu_z\tau_z\sin(ns)\big]+o(1)
                                                                    \tag{3}
\]
uniformly, with $T=-i\partial_z/k$. The bracket is $\cos(ns-\beta(s))$ for a smooth local angle because $\nu_z^2+\tau_z^2=1$. Away from the wall all these probes tend to zero and their second derivatives remain uniformly bounded on the whole compact truncation. More precisely the derivatives through order two of $W_n$ are uniformly bounded there.

The data are $O_{N}(n^{-N})$ in some $H^{-m(N)}(\Gamma_A)$ for each $N$ by repeated integration by parts in $s$. Hence the combined potential bounds of NVP56-5 give $O_N(n^{-N})$ in every fixed smooth norm on the exterior of $B$ up to any fixed radius. They also give that order in the weighted complex angular norm there stated, since applying $P(T)$ multiplies the far amplitude by $P(\omega_z)$. The far zone pointwise bound for each probe difference is $O_N(n^{-N}/R)$ by the same potentials with compact sources.

## 2. The whole curve, at all parameters

On a bounded truncation the difference of the interior terms from N458 is bounded by
\[
   \pi t\left\langle
        \int |P(T)W_n|\,d\sigma_f\right\rangle_\alpha .
\]
The open fluid measure here excludes the true boundary. The bound is $o(t)$ uniformly in $t$ by dominated convergence, (3), and the separate finite-mass bound for $\sigma_f$ in N458. It includes any internal simultaneous zero sheets. On the matched shell the other wall term is $o(t)$ by separation from the support. This proves that only the immediate wall term can contribute to the limit in (2).

On the unbounded part the positive parts in N458 vanish outside $R\le C(1+t)$, since $|g|=|U|\to1$ on $f=0$ and the probes are uniformly $O(R^{-1})$ there. The mass $\sigma_f(\{R_0<R<L\})$ is bounded by $C(1+L^3)$ uniformly in $\alpha$ by regularizing $|f|$ and integrating its equation, using bounded $f,\nabla f$. Dyadic summation gives an $O(1+L^2)$ bound after multiplication by $1/R$. Consequently the remote contribution to the difference is $O_N(n^{-N}(t+t^3))$. This proves the corresponding reduction for (1).

Use $a_\alpha,b_\alpha,c_\alpha$ from NVP56-3 for the original $v$, and $K$ from that note. By (3) the difference of the six wall terms divided by $t$ converges to
\[
 J(\chi)=\pi\int_{\Gamma_A}
 \left\langle |q_f|
    \left[\left\langle K(a_\alpha,b_\alpha,c_\alpha+\chi q_f\cos\theta)
                  \right\rangle_\theta-K(a_\alpha,b_\alpha,c_\alpha)\right]
 \right\rangle_\alpha\, dS .
\]
Here the rapid arclength phase is uniformly averaged by trigonometric approximation and integration by parts or the Riemann-Lebesgue lemma. No angle of $q_A$ needs to be selected. For a nonzero nonnegative $\chi$ supported where $q_A\ne0$,
\[
       J(0)=0,\qquad
       \lim_{L\to\infty}J(L\chi)/L
                     =-2\int_{\Gamma_A}\chi|q_A|^2\,dS<0.
\]
This follows from homogeneity, $K(0,0,c)=-2|c|$, and the averages of $|\cos\theta|$ and $q_f^2$. By continuity one fixed finite $L$ gives $J(L\chi)=-c_*$. Using this rescaled cutoff in the preceding construction proves (1) and (2).

The velocity of the unperturbed probe $v$ corresponds to $-\nu_z$, and $V_n$ has normal velocity data $(-\nu_z+\psi_n)$ at $A$ in the same linearized convention. For $\psi_n\ne0$ it is not the distinguished differential identity $V_n=(\partial_z-ik)U$. The construction does not show a matched deformation, does not change a wall of the original pair, and does not give an exact counterexample. It shows why continuity of the incoming test and arbitrarily accurate agreement of probe far patterns cannot force away the pressure slope without further use of that exact differential identity.