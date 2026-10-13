# A2 one-page frontier — first saved 2026-10-13 03:15:53 UTC

Scope: original strictly nested smooth CB pair, fixed unit plane, full shell
\(\Omega=D_+\setminus\bar D_-\); all resonances retained. Candidate advice
only, no native submission. Full Stage07 round33 proof (781 lines) read.

Set \(e=p^2\bar u-u\), \(f=4ikp^2\overline{Tu}\),
\(\kappa_-=p^2\bar q-q\), \(\kappa_+=p^2\bar r-r\). The second
complete zero wall imposes \(e|_{\Gamma_+}=0\) and
\(\partial_{\nu_+}e=\kappa_+\), NOT zero Neumann data. Bilinear Green:
\[
\int_{\Gamma_+}Z\kappa_+-\int_{\Gamma_-}Z\kappa_-
=4ik\int_\Omega Zp^2\overline{Tu}\qquad (LZ=0).
\]
Using the complete inner-exterior Poisson kernel gives the weak nonlocal
identity
\[
\kappa_-(y)=\int_{\Gamma_+}P(x,y)\kappa_+(x)dS_x
-4ik\int_\Omega P(x,y)p(x)^2\overline{Tu(x)}dx.
\]
Actual original sources are \(u=p-S_-q\), \(Tu=-TS_-q\), and
\(r=ik(d\cdot\nu_+)p-\partial_{\nu_+}S_-q\).
With the ENTIRE shell projection, \(c=\Pi Ju-u\),
\(h=4ikR_\Omega JTu\), the two normal constraints are
\(\partial_{\nu_\pm}c=\kappa_\pm-\partial_{\nu_\pm}h\).

First unpaid arrow: prove a source-specific sign/smallness relation for the
mixed outer-wall/forced-volume functional. Neither the physical conormal
data nor the forced-volume term follows a homogeneous contraction.
New explicit realization: with \(W=G_-*(\kappa_+\delta_{\Gamma_+})\),
\(V=G_-*(1_\Omega f)\), one has \(1_\Omega e=W-V\), hence
\((V,f)_\Omega-(W,f)_\Omega=4k^2\|u\|^2>0\).
The actual nonlocal mixed term \((W,f)_\Omega\) is expanded in PROOF.md
(A2.11)–(A2.12). Its real part remains unpaid; radiation gives only an
imaginary-part identity. Next: retain the complete resonant correction
and check all source/radiation cross terms.

Dependencies: accepted 4cd51a75ed22d09d (full proof read); Poisson convention
from ccec61f8b1a236b2 (statement and relevant proof passages read).
General N/CB uniqueness remains open.

03:22 extension: the entire outer-wall operator obeys
\(\mathsf S r=\mathsf S\bar r=0\), hence
\[
V|_{\Gamma_+}=[\mathsf S,M_{p^2}]\bar r
=\int_{\Gamma_+}G_-(x,z)[p(z)^2-p(x)^2]\bar r(z)dS_z.
\]
With \(H=\operatorname{Re}G_-\), \(t=d\cdot(z-x)\),
\(B=r(x)\bar r(z)\), the real mixed term is exactly
\[
\operatorname{Re}(W,f)=\iint H[(\cos(2kt)-1)\operatorname{Re}B
-\sin(2kt)\operatorname{Im}B].
\]
The sine term is symmetric under exchange of the two wall points and
survives. This is the concrete current source residual; see A2.22–A2.25.
