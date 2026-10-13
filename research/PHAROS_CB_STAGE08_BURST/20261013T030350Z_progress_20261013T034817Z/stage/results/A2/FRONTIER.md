# A2 frontier — checkpoint 2026-10-13 03:31 UTC

First version saved 03:15:53 UTC. Scope: any original strictly nested smooth
CB equal-data pair, fixed coefficient-one plane, entire shell and every
resonant mode. Advice/candidate only; no native submission.

Put \(e=p^2\bar u-u\), \(f=4ikp^2\overline{Tu}\),
\(\kappa_-=p^2\bar q-q\), \(\kappa_+=p^2\bar r-r\).
The actual second wall has zero Dirichlet defect and normal defect
\(\kappa_+\). Complete Green gives
\[
\int_{\Gamma_+}Z\kappa_+-\int_{\Gamma_-}Z\kappa_-=\int_\Omega Zf
\quad(LZ=0).
\]
With the outgoing inner-exterior Dirichlet Green kernel, set
\(W=G_-*(\kappa_+\delta_{\Gamma_+})\), \(V=G_-*(1_\Omega f)\).
Then \(1_\Omega e=W-V\), including both complete conormal conditions:
\[
\mathcal V-\mathcal C:=(V,f)_\Omega-(W,f)_\Omega
=4k^2\|u\|^2>0,\qquad
\Im\mathcal V=\Im\mathcal C=-\gamma\|\mathfrak F\|^2.
\]

The explicit second-wall result is
\[
V|_{\Gamma_+}=[\mathsf S,M_{p^2}]\bar r
=\int_{\Gamma_+}G_-(x,z)[p(z)^2-p(x)^2]\bar r(z)\,dS_z.
\]
Here \(\mathsf S r=\mathsf S\bar r=0\); its whole kernel is the complete
shell conormal eigenspace. Nothing is deleted.
For \(H=\Re G_-\), \(t=d\cdot(z-x)\), \(B=r(x)\bar r(z)\),
\[
\Re\mathcal C=\iint H[(\cos(2kt)-1)\Re B-\sin(2kt)\Im B].
\]
The sine product is symmetric, not an odd term to discard. Equivalently,
with the actual real \(\beta=\Im(\bar p r)\),
\[
\Re\mathcal C=4\iint H\cos(kt)\beta(x)\beta(z),
\qquad \int\beta=-\gamma\|F\|^2<0.
\]
Every quantity retains \(u=p-S_-q\), \(f=-4ikp^2\overline{TS_-q}\) and
\(r=ik(d\cdot\nu_+)p-\partial_{\nu_+}S_-q\).

Further evaluated source term: the regularized diagonal coefficient is
\(k\varepsilon^3 d_T\cdot j_{r/p}/6\). Its radiation-weighted integral obeys
\[
\int_{\Gamma_+}(d\cdot\nu_+)d_T\cdot j_{r/p}
=E_D+k\int_{\Gamma_+}(d\cdot\nu_+)^3|r|^2.
\]
The cubic complete-wall moment remains after the Fwd terms cancel.

**First unpaid arrow:** an independent original-pair bound making the
explicit left side of PROOF (A2.25) nonpositive. No sign estimate is proved.
This is an explicit necessary coupling/remaining functional, not N exclusion.

Dependencies: full accepted 4cd51a75ed22d09d/round33 proof; relevant
ccec61f8b1a236b2 Poisson, outgoing inverse, jump and radiation proofs read.
Author self-audit: REVIEW.md. N/CB/SC remain open; X not addressed.
