# NWB51-2. Complete joint angular loss with either sign and with exact pressure cancellations

Suppose the true $A$ is axial and an actual match yields a smooth complete outer wall $B$ in the analytic exterior of $A$. In particular the positive-radius meridian of $B$ is analytic by the simple-direction Taylor argument in NSF50-5. This part does not distinguish the pure match from R998. Retain the pressure and resolvent notation of NWB51-1.

For each nonzero $(\phi,\psi)\in E\oplus E$ put
\[
 Z_t=C R_t\gamma^*\left(\frac{\bar p q_\phi}{1-t}
                             +\frac{-p q_\psi}{-1-t}\right).
\]
Its angular values over every nonempty open real interval, ignoring the isolated exceptional parameters, span an infinite-dimensional space. In particular for each fixed finite-dimensional $L\subset L^2(S^2)$ and each such interval $I$ there is a number $\epsilon(I,L)>0$ with
\[
 \frac{c_0}{\pi}\int_I\|(1-\Pi_L)Z_t\|^2dt
                \ge \epsilon(I,L)\,2k^2(\|\phi\|^2+\|\psi\|^2).
 \tag{1}
\]
No common one-bank pressure twist has to be excluded beforehand.

Indeed multiplication by $1-t^2$ removes both displayed denominators. The resulting source $r_t=(1+t)\bar p q_\phi+(1-t)p q_\psi$ is affine in $t$ with smooth analytic meridian coefficients, by the conormal proof of NSF50-6. It cannot vanish identically by the two Dirichlet Cauchy conditions and injectivity of each mode-to-conormal map. If $r_0=0$, divide by $t$ and obtain a constant nonzero source. Thus it is enough to prove the angular assertion for the nonzero analytic source at zero after this possible division.

A finite-dimensional angular span on the given interval would contain the analytic continuations in the lower half-plane by scalar testing and the identity theorem. The span of the values at positive real parameters would itself be finite dimensional and would also contain their lower half-plane continuation. At every fixed positive real parameter the outgoing fields of these patterns have analytic outer Cauchy traces. The local proof in NSF50-8 only used the analytic coefficient of the given smooth pressure, and therefore applies to the new linear combinations as well. Taking the norm limit at $-i y$, $y\downarrow0$, the limiting pattern is $D(Y_0-\Lambda)^{-1}r$, where $r$ is the nonzero limiting source after the division and $Y_0$ is the zero-conductivity chord transfer of NSF50-2. This pattern would have analytic outer Cauchy traces by finite-dimensionality and Rellich.

But with $g=(Y_0-\Lambda)^{-1}r$, that would make $g$, $\Lambda g$ and $Y_0g$ analytic along the positive-radius outer meridian. On lower endpoints $Y_0g=ik\nu_z g$, so analyticity gives the same equation everywhere on this meridian. On the open upper shadow patch from $A$ the true transfer gives $Y_0g=-ik\nu_z g$, with $\nu_z>0$. Hence $g=0$ there and throughout by continuation, forcing $r=0$. This contradiction proves the infinite-span assertion. For all angular modes the representation uses the finitely many azimuthal orders of the finite-dimensional eigenspace, invariant under rotations. Finally (5) of NWB51-1 gives boundedness on the whole signed space. A zero of the transverse integral would contradict the infinite span by analytic continuation, and compactness of the unit sphere in $E\oplus E$ proves (1).

The exceptional cancellation $r_0=0$ would amount to a one-bank twist of the two conormals, not a free choice of a solution on the other side of $A$. The division above shows explicitly that this possibility does not restore finite angular closure.
