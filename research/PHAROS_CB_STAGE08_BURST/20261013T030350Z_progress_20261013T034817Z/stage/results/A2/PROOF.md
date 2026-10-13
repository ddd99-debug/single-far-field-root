# A2: actual phase-defect coupling — working candidate

Native helper output only; not a verified fact and not submitted.

First formula saved at 2026-10-13 03:12:02.392628160 UTC (file creation
timestamp, checked during the final audit). The assignment supplies
\[
p(x)=e^{ikd\cdot x},\qquad Ju=p^2\overline u,\qquad e=Ju-u,
\qquad (\Delta+k^2)e=4ikJ(\partial_d-ik)u.
\]
The requested derivation concerns the second complete Dirichlet zero wall and
the mixed terms of this forced equation. This initially recorded identity has
now been checked against the full accepted source and exact wall conventions.
No physical contraction is claimed.

Hypotheses throughout: fix arbitrary \(k>0,d\in\mathbb S^2\) before choosing
the two original obstacles, and keep the coefficient of \(p\) exactly one.
Their materials are path connected, their complete compact one-sided embedded
boundaries are \(C^\infty\) and connected, and their own complete exteriors
are connected. Assume \(\overline D_-\Subset D_+\) and equality of the complete
complex far fields in FF4 normalization. Thus \(U_-=U_+\) on all \(G_+\).
No convexity, analytic-wall, genus, simplicity or nonresonance assumption is
added. Every conclusion below is a necessary identity for such a hypothetical
pair; none excludes it. Define \(L=\Delta+k^2\).

On the entire shell let \(\Pi\) be the \(L^2\) projection onto the ENTIRE
kernel of the variational Dirichlet \(L_\Omega\), \(Q=I-\Pi\), and
\(R_\Omega=(L_\Omega|_{\ker L_\Omega^\perp})^{-1}Q\). Use the complete
kernel and the actual complement inverse, not a uniform spectral gap.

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
W|_{\Gamma_+}&=V|_{\Gamma_+},\\
\partial_{\nu_+}^{\rm int}W-\partial_{\nu_+}V&=\kappa_+,\\
\partial_{\nu_+}^{\rm ext}W-\partial_{\nu_+}V&=0,\\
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

The volume limit can alternatively be justified by the fixed outgoing
inverse proved in ccec61f8b1a236b2 §1 (now read): on an enclosing smooth
exterior truncation its exact spherical DtN form is an invertible bounded
map from zero-inner-trace \(H^1\) to its dual. Approximate
\(1_\Omega f\) in \(L^2\) by smooth compact volume sources. Their outgoing
solutions converge in \(H^1\), hence in the volume and trace pairings
below, to the unique \(V\). This defines every volume double integral
in the displayed formulas by the same convergent weak limit and requires
no pointwise eigenfunction-kernel expansion.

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
 \overline{G_-(x,y)}\,\overline{f(y)}f(x)\,dy\,dx,\\
\mathcal C&=\int_\Omega\!\int_{\Gamma_+}
 \overline{G_-(x,z)}\,\overline{\kappa_+(z)}f(x)\,dS_z\,dx.
\end{aligned}
\tag{A2.11}
\]
The weak potential definition in (A2.6) also defines these pairings,
so no unsupported boundary limit or kernel rearrangement is needed.
Every input is fixed by the ORIGINAL unit-plane source:
\(S_-q(x)=\int_{\Gamma_-}\Phi_k(x-y)q(y)\,dS_y\), where
\(\Phi_k(z)=e^{ik|z|}/(4\pi|z|)\) and \(L\Phi_k=-\delta_0\).
\[
\begin{aligned}
u&=p-S_-q,\\
f&=-4ikp^2\overline{T S_-q},\\
r&=ik(d\cdot\nu_+)p-\partial_{\nu_+}S_-q,\\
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

## Radiation and full resonant terms: exact checks on the mixed functional

Let \(\mathfrak F\) be the FF4 far field of \(V\). Equation (A2.7)
makes it also the far field of \(W\), since \(\widetilde e=0\) in the
entire \(G_+\). This is equality of two AUXILIARY outgoing mathematical
fields built from the actual sources, not an additional physical datum.
With \(\gamma=k/(16\pi^2)\), the complete source-energy identities give
\[
\operatorname{Im}\mathcal V
=\operatorname{Im}\mathcal C
=-\gamma\|\mathfrak F\|_{L^2(\mathbb S^2)}^2.
\tag{A2.13}
\]
To check both signs, \(LV=-1_\Omega f\), zero inner trace and outgoing
Green give
\(-\operatorname{Im}\int\bar V f=\gamma\|\mathfrak F\|^2\).
For \(W\), the corresponding source is \(-\kappa_+\delta_{\Gamma_+}\).
Writing \(w=W|_{\Gamma_+}=V|_{\Gamma_+}\), Green within the shell gives
\[
\mathcal C=\int_{\Gamma_+}\bar w\kappa_+.
\tag{A2.14}
\]
Indeed \(LW=0\) in \(\Omega\), \(W=0\) at \(\Gamma_-\), and
\(e=0\) at both walls, so \((W,Le)=\int_{\Gamma_+}\bar w\kappa_+\).
The source-energy identity for \(W\) therefore gives the same negative
imaginary part. Radiation positivity has completely canceled from
\(\mathcal V-\mathcal C\); it supplies no sign for its real part.

The FULL spectral correction is still present in this kernel formula.
For \(\alpha=\Pi Ju\), \(c=\alpha-u\), \(h=QJu=R_\Omega f\),
\[
\begin{aligned}
e&=c+h,\\
\mathcal C&=\int_{\Gamma_+}\bar w\,\partial_{\nu_+}h,\\
\int_{\Gamma_+}\bar w\,\partial_{\nu_+}c&=0.
\end{aligned}
\tag{A2.15}
\]
The last equality is Green between the homogeneous shell fields \(W,c\),
whose inner traces are both zero and whose \(c\) trace is zero on both
walls. It is a tested conormal annihilation, NOT deletion of \(c\).
In fact the accepted lower bound remains
\[
\|c\|\geq(1-2^{-1/2})\|u\|>0.
\tag{A2.16}
\]
If \(\{\phi_\ell\}\) is the complete real orthonormal Dirichlet
Laplacian basis, with every multiplicity, then
\[
h=\sum_{\lambda_\ell\ne k^2}
\frac{(\phi_\ell,f)}{k^2-\lambda_\ell}\phi_\ell,
\qquad
(h,f)=\sum_{\lambda_\ell\ne k^2}
\frac{|(\phi_\ell,f)|^2}{k^2-\lambda_\ell}
=-4k^2\|u\|^2.
\tag{A2.17}
\]
This series converges in the variational operator graph norm; the scalar
series converges absolutely, with BOTH denominator signs. At the smooth
shell scope its conormal trace converges in \(H^{-1/2}\), as follows
directly from the weak conormal bound by \(\|h\|_{H^1}+\|Lh\|_2\).
Thus (A2.15) and (A2.17) are compatible without assuming convergence of
pointwise eigenfunction normal series.

## A nonzero complete-wall defect moment fixed by the original plane

There is a direct check against trying to set the second-wall conormal
defect to zero. For the ORIGINAL common far field \(F\), the accepted
source and optical formulas give, separately on BOTH complete walls,
\[
\int_{\Gamma_\pm}\bar p\,\kappa_\pm
=2i\operatorname{Im}F(d)
=2i\gamma\|F\|_{L^2(\mathbb S^2)}^2\ne0.
\tag{A2.18}
\]
Proof: \(F(d)=-\int_{\Gamma_\pm}\bar p\,q_\pm\), whereas
\(\bar p\kappa_\pm=p\bar q_\pm-\bar p q_\pm\). Integrating yields
\(-\overline{F(d)}+F(d)\). The strict nonzero conclusion is the accepted
nontrivial-source/optical input, not a sign assumption on the pointwise
densities. This formula retains all critical zeros automatically.

The bulk source has exactly ZERO plane moment:
\[
\int_\Omega\bar p f
=4ik\int_\Omega p\overline{Tu}
=4ik\int_\Omega\partial_d(p\bar u)=0.
\tag{A2.19}
\]
The last equality follows from \(u\in H_0^1(\Omega)\). Thus the two
equal, nonzero moments in (A2.18) are fully consistent with (A2.2) tested
by \(\bar p\). The second wall transfers the defect moment; it does not
annihilate it. Quantitatively,
\[
\|\kappa_+\|_{L^2(\Gamma_+)}
\geq \frac{2\gamma\|F\|_2^2}{|\Gamma_+|^{1/2}}>0.
\tag{A2.20}
\]
This is a necessary lower bound for the ACTUAL normal defect, not a
contradiction. It cannot be replaced by an upper bound using compression
in the unrelated shell-volume norm.

## Exact second-wall phase commutator and its surviving sine term

This further evaluates (A2.11) using the COMPLETE second-wall relation.
Let \(\mathsf S\) be the outgoing inner-Dirichlet Green single-layer
trace on the outer wall:
\[
(\mathsf S\sigma)(x)=\int_{\Gamma_+}G_-(x,z)\sigma(z)\,dS_z,
\quad x\in\Gamma_+.
\]
Since \(u\) and \(\bar u\) solve the real shell equation and vanish on
both walls, extension by zero into \(G_+\) and outgoing uniqueness give
\[
\mathsf S r=0,\qquad \mathsf S\bar r=0.
\tag{A2.21}
\]
These identities hold for the normal trace of EVERY shell eigenfunction.
Conversely, if \(\mathsf S\sigma=0\), its outgoing potential is zero in
\(G_+\) and a shell eigenfunction inside, with outer derivative
\(\sigma\). Thus, at smooth density scope,
\(\ker\mathsf S=\partial_{\nu_+}\ker L_\Omega\); every resonant mode is
retained. This follows from the full layer jump and outgoing uniqueness,
with no division by \(r\).

Writing \(\tau=p^2\bar r\) and \(M\sigma=p^2\sigma\), (A2.8) and
(A2.21) give the identity on the WHOLE outer wall
\[
\boxed{
\int_\Omega G_-(x,y)f(y)\,dy
 = (\mathsf S\tau)(x)
 = ([\mathsf S,M]\bar r)(x)
 =\int_{\Gamma_+}G_-(x,z)[p(z)^2-p(x)^2]\bar r(z)\,dS_z.
}
\tag{A2.22}
\]
The bracket is \(O(|x-z|)\) and removes the leading
\(1/|x-z|\) singularity of the surface kernel. The correction in
\(G_-\) to the free fundamental solution is smooth near
\(\Gamma_+\times\Gamma_+\), since that wall is positively separated
from \(\Gamma_-\). This regularizes an ACTUAL normal-source identity;
it does not provide a geometry-independent small norm.

The mixed work reduces to a full boundary quadratic:
\[
\mathcal C=(\mathsf S\tau,\tau)_{\Gamma_+}.
\tag{A2.23}
\]
Indeed (A2.14) is \((w,\tau-r)\). Green between \(W\) and the original
shell eigenfunction \(u\) gives \((w,r)=0\); this is not an assumption
that \(w=0\). Also \(w=\mathsf S\tau\) by (A2.22).

Set \(H(x,z)=\operatorname{Re}G_-(x,z)\), real symmetric by Green
reciprocity. Both equations in (A2.21) and their conjugates imply
\(Hr=H\bar r=0\). Put
\[
t(x,z)=d\cdot(z-x),\qquad B(x,z)=r(x)\overline{r(z)}.
\]
The exact remaining real source functional is
\[
\boxed{
\operatorname{Re}\mathcal C
=\iint_{\Gamma_+\times\Gamma_+}H(x,z)
\left[(\cos(2kt)-1)\operatorname{Re}B(x,z)
-\sin(2kt)\operatorname{Im}B(x,z)\right]\,dS_z\,dS_x.
}
\tag{A2.24}
\]
To check the conjugations, (A2.23) has integrand
\(\overline{G_-(x,z)}\,\overline{\tau(z)}\tau(x)\).
Its real part, using symmetry, is
\(H(x,z)\operatorname{Re}[\overline{\tau(x)}\tau(z)]\);
the imaginary part of the Green kernel contributes a purely imaginary
scalar because that kernel is also real symmetric. Finally
\(\overline{\tau(x)}\tau(z)=e^{2ikt}B(x,z)\).
Subtracting the zero unmodulated quadratic from \(Hr=0\) gives (A2.24).

The sine term survives: both \(\sin(2kt)\) and
\(\operatorname{Im}B(x,z)\) change sign under \(x\leftrightarrow z\),
so their PRODUCT is symmetric. It is not an odd integrand. No global
phase choice makes the actual \(r\) real, and no such choice is imposed.
Near the diagonal, smoothness gives
\(\operatorname{Im}B(x,z)=O(|x-z|)\), while
\(\cos(2kt)-1=O(|x-z|^2)\). The bracket is therefore
\(O(|x-z|^2)\); with the Green singularity its real integrand is
\(O(|x-z|)\). No diagonal points or critical zeros have been deleted.

The exact remaining source comparison is consequently
\[
\operatorname{Re}\iint_{\Omega^2}\overline{G_-(x,y)}
 \overline{f(y)}f(x)\,dy\,dx
-\iint_{\Gamma_+^2}H(x,z)
 [(\cos(2kt)-1)\operatorname{Re}B-\sin(2kt)\operatorname{Im}B]\,dS_z\,dS_x
 =4k^2\int_\Omega|p-S_-q|^2>0.
\tag{A2.25}
\]
Here \(f,r\) are the full original-source expressions (A2.12).
An INDEPENDENT original-pair argument that the left side is nonpositive
would exclude N. Neither the volume compression, radiation positivity,
nor removal of the diagonal singularity establishes that comparison.
In particular any prospective estimate must handle the retained
sine/normal-phase term in (A2.24).

## Further evaluation on the actual normal-phase data

The sine term can be recombined, but not dropped, by returning to the
real gauge-normal defect
\[
\beta=\operatorname{Im}(\bar p r),\qquad
\kappa_+=-2ip\beta,\qquad
\int_{\Gamma_+}\beta=-\gamma\|F\|_2^2<0.
\]
Since \(\mathsf S r=0\) and \((w,r)=0\), (A2.23) is also
\(\mathcal C=(\mathsf S\kappa_+,\kappa_+)\). As \(\beta\) is REAL,
symmetry gives the exactly equivalent full-wall formula
\[
\operatorname{Re}\mathcal C
=4\iint_{\Gamma_+^2}H(x,z)
 \cos(kd\cdot(z-x))\,\beta(x)\beta(z)\,dS_z\,dS_x.
\tag{A2.26}
\]
Thus (A2.24)'s sine term is not a new independent degree of freedom:
together with its cosine term it encodes this actual signed real
normal source. Neither the negative total mass of \(\beta\) nor the
pointwise reality of \(\beta\) gives positivity of the REAL Helmholtz
Green quadratic (A2.26). No such positivity is assumed. Equations
(A2.24) and (A2.26) give two checkable realizations of the SAME remaining
functional, not two separate results.

Its local source content is also explicit. Write
\[
j_r=\operatorname{Im}(\bar r\nabla_{\Gamma_+}r),\qquad
j_{r/p}=j_r-k|r|^2d_T,
\quad d_T=d-(d\cdot\nu_+)\nu_+.
\]
No division by a zero of \(r\) occurs: \(r/p\) is always defined.
At a fixed \(x\in\Gamma_+\), use a smooth tangential chart
\(z=x+\xi+O(|\xi|^2)\). The bracket in (A2.24) has the expansion
\[
(\cos(2kt)-1)\operatorname{Re}B-\sin(2kt)\operatorname{Im}B
=2k(d_T\cdot\xi)(j_{r/p}\cdot\xi)+O(|\xi|^3).
\tag{A2.27}
\]
Indeed \(t=d_T\cdot\xi+O(|\xi|^2)\),
\(\operatorname{Im}B=-j_r\cdot\xi+O(|\xi|^2)\), and
\(\operatorname{Re}B=|r|^2+O(|\xi|)\). Substitution gives (A2.27),
including its sign. Multiplying by the leading Green kernel gives
\(k(d_T\cdot\xi)(j_{r/p}\cdot\xi)/(2\pi|\xi|)+O(|\xi|^2)\).
Thus even the regularized diagonal contribution involves the actual
demodulated normal phase current, not a nonnegative \(|r|^2\) term.
At points where \(r=0\) or \(d_T=0\), the stated leading term vanishes
and the remainder still applies. No point or wall component is removed.

For example, integrating this local expression over a tangential disk
of radius \(\varepsilon\) at fixed \(x\) gives
\[
\int_{|\xi|<\varepsilon}H(x,z)
 [(\cos(2kt)-1)\operatorname{Re}B-\sin(2kt)\operatorname{Im}B]\,dS_z
=\frac{k\varepsilon^3}{6}\,d_T\cdot j_{r/p}(x)
 +O(\varepsilon^4).
\tag{A2.28}
\]
The coefficient follows from
\(\int_0^{2\pi}(d_T\cdot\theta)(j_{r/p}\cdot\theta)d\theta
=\pi d_T\cdot j_{r/p}\) and
\(\int_0^\varepsilon\rho^2d\rho=\varepsilon^3/3\).
This is a local audit of the exact full-wall kernel, not a replacement
of (A2.25) by a small patch or a geometric restriction.

## Actual derivative-radiation audit of the local phase current

The current in (A2.27) connects to the original outgoing derivative field,
with a remaining complete source term. Put \(\delta=d\cdot\nu_+\),
\(v=TU_+\) on the complete outer exterior, and retain
\[
\operatorname{Fwd}=2\gamma k\int_{\mathbb S^2}(1-d\cdot\omega)|F|^2,
\qquad
E_D=\gamma k^2\int_{\mathbb S^2}(1-d\cdot\omega)^2|F|^2.
\]
The accepted complete-wall traces are
\[
v=\delta r,\qquad
\partial_{\nu_+}v=d_T\cdot\nabla_{\Gamma_+}r
 -(\operatorname{div}_{\Gamma_+}\nu_+)\delta r-ik r.
\]
The outgoing energy flux of \(v\) is \(E_D\). Green on the entire outer
exterior, with its negative inner fluid normal, gives
\[
E_D
=\operatorname{Im}\int_{\Gamma_+}\overline v\,\partial_{\nu_+}v
=\int_{\Gamma_+}\delta\,d_T\cdot j_r
 -k\int_{\Gamma_+}\delta|r|^2.
\]
Using the accepted force identity \(\int\delta|r|^2=-\operatorname{Fwd}\),
\[
\int_{\Gamma_+}\delta\,d_T\cdot j_r
=E_D-k\operatorname{Fwd}<0.
\tag{A2.29}
\]
For the DEMODULATED current occurring in (A2.27), the actual identity is
\[
\boxed{\int_{\Gamma_+}\delta\,d_T\cdot j_{r/p}
=E_D+k\int_{\Gamma_+}\delta^3|r|^2.}
\tag{A2.30}
\]
Indeed \(j_{r/p}=j_r-k|r|^2d_T\), \(|d_T|^2=1-\delta^2\), and the two
linear \(\operatorname{Fwd}\) terms cancel. The cubic complete-wall source
moment survives. Neither boundary connectedness nor the force identity
supplies its sign or makes it a new gain.

For the \(\delta(x)\)-weighted integral of the local disk contribution in
(A2.28), compact smoothness makes the remainder uniform and yields
\[
\frac{k\varepsilon^3}{6}
\left(E_D+k\int_{\Gamma_+}\delta^3|r|^2\right)+O(\varepsilon^4).
\tag{A2.31}
\]
This is an actual-source check on the SAME nonlocal functional. It does
not control the full off-diagonal part, and the cubic moment must not be
discarded to claim a sign.
