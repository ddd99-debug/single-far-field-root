# A2: actual phase-defect coupling — working candidate

Native helper output only; not a verified fact and not submitted.

First formula saved immediately, 2026-10-13 03:12 UTC. The assignment supplies
\[
p(x)=e^{ikd\cdot x},\qquad Ju=p^2\overline u,\qquad e=Ju-u,
\qquad (\Delta+k^2)e=4ikJ(\partial_d-ik)u.
\]
The requested derivation concerns the second complete Dirichlet zero wall and the
mixed terms of this forced equation. The displayed identity is recorded here
as the assignment's starting identity, pending checking against its full
source and the exact wall conventions. No contraction or physical consequence
is claimed at this point.

## First actual derivation: two complete-wall Cauchy balance

Assume the original strictly nested CB pair, with
\(\overline D_-\Subset D_+\), and put
\(\Omega=D_+\setminus\overline D_-\), \(u=U_-|_\Omega\),
\(q=\partial_{\nu_-}U_-\), \(r=\partial_{\nu_+}U_-\).
Both normals point from their material into their own exterior, so the
outward shell normal is \(-\nu_-\) at the inner wall and \(\nu_+\) at
the outer wall. Define
\[
\kappa_-=p^2\bar q-q,\qquad \kappa_+=p^2\bar r-r,
\qquad f=4ikp^2\overline{Tu},\quad T=\partial_d-ik.
\tag{A2.1}
\]
Then \(e=0\) on BOTH complete walls and
\(\partial_{\nu_\pm}e=\kappa_\pm\). For every smooth Helmholtz test
\(Z\) on the closed shell, bilinear Green gives the actual mixed identity
\[
\int_{\Gamma_+}Z\kappa_+
-\int_{\Gamma_-}Z\kappa_-
=4ik\int_\Omega Zp^2\overline{Tu}.
\tag{A2.2}
\]
No second source or radiation assumption on \(e\) was used. This is
already a coupled constraint, not an independent condition
\(\kappa_+=0\). For an outgoing Dirichlet test with arbitrary smooth
inner trace \(g\), using the exact inner-exterior Poisson kernel
\(P(x,y)=\partial_{\nu_y}G_-(x,y)\), (A2.2) formally reads
\[
\kappa_-(y)=\int_{\Gamma_+}P(x,y)\kappa_+(x)\,dS_x
-4ik\int_\Omega P(x,y)p(x)^2\overline{Tu(x)}\,dx.
\tag{A2.3}
\]
The last formula is to be read initially by testing against \(g\);
the full proof below will specify its boundary/volume interpretation.
The second wall and the forced bulk term must be kept together.

The complete resonant correction is \(c=\Pi Ju-u\) and the complete
complement is \(h=4ikR_\Omega JTu\), so \(e=c+h\). Consequently
\[
\partial_{\nu_+}c=\kappa_+-\partial_{\nu_+}h,
\qquad
\partial_{\nu_-}c=\kappa_--\partial_{\nu_-}h.
\tag{A2.4}
\]
This is the exact Cauchy constraint on the resonant defect. A sign or
source estimate capable of excluding the actual \(q,r\) has not yet been
derived. The old compression bound cannot delete either term in (A2.4).

## Complete nonlocal realization and actual mixed source work

All assertions below are candidate derivations, not accepted facts. The
Green construction, trace convention and outgoing uniqueness are exactly
those of accepted ccec61f8b1a236b2, proof §§0.1, 0.2, 0.5, 2 and 6 at their
smooth original-domain scope. Its relevant proof passages have now been
read. The modulation and energy input is accepted 4cd51a75ed22d09d, whose
entire Stage07 round33 proof was read.

Extend the shell defect by zero into the complete outer exterior, keeping
the original inner exterior as ambient domain:
\[
\widetilde e=1_\Omega e\quad\hbox{on }G_-.
\]
This is an \(H^1\) function of compact support in \(\overline\Omega\)
relative to \(\overline G_-\), with zero inner trace. Its distributional
equation in the OPEN set \(G_-\) is
\[
L\widetilde e=1_\Omega f-\kappa_+\delta_{\Gamma_+}.
\tag{A2.5}
\]
There is no inner-wall delta in this ambient open domain. The minus sign
at the outer wall follows either from the jump (zero exterior derivative
minus shell derivative) or by integrating the zero-trace shell function
twice by parts. This compact RELATIVE defect is distinct from the
nonoutgoing individual-exterior defect \(JU_--U_-\).

Define the actual outgoing surface and volume potentials
\[
W(x)=\int_{\Gamma_+}G_-(x,z)\kappa_+(z)\,dS_z,
\qquad
V(x)=\int_\Omega G_-(x,y)f(y)\,dy.
\tag{A2.6}
\]
Their equations are \(LW=-\kappa_+\delta_{\Gamma_+}\) and
\(LV=-1_\Omega f\), both with zero inner trace. Thus outgoing uniqueness
in the COMPLETE \(G_-\) gives
\[
\boxed{\widetilde e=W-V.}
\tag{A2.7}
\]
In particular the second complete wall imposes the NONLOCAL Cauchy data
\[
\begin{aligned}
W|_{\Gamma_+}&=V|_{\Gamma_+},\
\partial_{\nu_+}^{\rm int}W-\partial_{\nu_+}V&=\kappa_+,\
\partial_{\nu_+}^{\rm ext}W-\partial_{\nu_+}V&=0,\
\partial_{\nu_-}W-\partial_{\nu_-}V&=\kappa_-.
\end{aligned}
\tag{A2.8}
\]
The volume potential has no derivative jump across \(\Gamma_+\), while
the single layer has jump \(-\kappa_+\). All complete-wall terms remain.

Existence here requires no shell inverse and hence no nonresonance.
For precision, construct \(W\) by the accepted outgoing Green single
layer and first set \(V=W-\widetilde e\). Equation (A2.5) gives the asserted
volume equation and outgoing condition. Green representation, or smooth
volume approximation in the weak formula, identifies this \(V\) with the
second integral in (A2.6). This argument supplies the needed finite-energy
and conormal interpretation for the ACTUAL source without asserting a
singular-kernel bound uniform over freely prescribed wall densities.

Taking its inner conormal recovers (A2.3). In particular (A2.3) is an
equality of weak conormal distributions, justified by testing against an
arbitrary smooth inner Dirichlet trace and using its outgoing Poisson
extension. For smooth actual data the resulting conormal is smooth.

Here is the explicit mixed functional left by this construction. With
\((a,b)_\Omega=\int_\Omega\bar a b\), put
\[
\mathcal V=(V,f)_\Omega,
\qquad \mathcal C=(W,f)_\Omega.
\tag{A2.9}
\]
From (A2.7) and the accepted full-shell identity
\((e,f)_\Omega=-4k^2\|u\|_2^2\),
\[
\boxed{\mathcal V-\mathcal C=4k^2\|u\|_2^2>0.}
\tag{A2.10}
\]
This is a COMPLEX equality with a real right-hand side. Written without
hidden response notation, its two terms are
\[
\begin{aligned}
\mathcal V&=\int_\Omega\!\int_\Omega
 \overline{G_-(x,y)}\,\overline{f(y)}f(x)\,dy\,dx,\
\mathcal C&=\int_\Omega\!\int_{\Gamma_+}
 \overline{G_-(x,z)}\,\overline{\kappa_+(z)}f(x)\,dS_z\,dx.
\end{aligned}
\tag{A2.11}
\]
The weak potential definition in (A2.6) also defines these pairings,
so no unsupported boundary limit or kernel rearrangement is needed.
Every input is fixed by the ORIGINAL unit-plane source:
\[
\begin{aligned}
u&=p-S_-q,\
f&=-4ikp^2\overline{T S_-q},\
r&=ik(d\cdot\nu_+)p-\partial_{\nu_+}S_-q,\
\kappa_+&=p^2\bar r-r.
\end{aligned}
\tag{A2.12}
\]
The walls are separated, so the formula for \(r\) is pointwise smooth.
The volume formula is the actual smooth own-exterior derivative; no
free density, phase division, omitted zero of \(q,r\), or truncated
eigenspace has been substituted.

The term \(\mathcal C\) is the actual nonlocal outer-wall/volume-source
coupling sought here. It is not zero merely because both original total
fields vanish on \(\Gamma_+\): \(W\) has the trace in (A2.8), not the
zero trace of \(e\). An independent original-source inequality
\(\operatorname{Re}\mathcal V\leq\operatorname{Re}\mathcal C\)
would contradict (A2.10); none has been established. Radiation positivity
only controls the imaginary parts, as checked next, and cannot be used
as that missing real-part inequality.
