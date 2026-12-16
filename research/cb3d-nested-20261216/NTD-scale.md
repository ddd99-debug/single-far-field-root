# NTD-02. Separation on a growing scale

Use the proof and hypotheses of NTD-decay, with the following quantitative
version of the initial bound. On the whole cone
\[
            c s/20<|t|<K_s s,\qquad K_s\to\infty,
\]
assume \(\sup_\sigma |G_\sigma(t,b_0)|\le C|P_{-\epsilon}(a_0,b_0)|\),
with \(C\) independent of \(s\), as holds at successful high N142 hits
with \(|a_0|\le Cs,\ |\Im a_0|\ge cs\). As there let
\(\delta_s=\sup_{D,\ |a|\ge cs/2}|b|\to0\). A distinct companion on
the same local mark cannot have
\[
            D_s:=\max(1,|a'_0-a_0|)
                  =o(\min(s,K_s,1/\delta_s)).                         \tag{1}
\]
Here large \(K_s\) may be selected by diagonalization; no rate for the
original N142 error when \(K\) varies is presumed.

## Rescaled proof

Write \(D=D_s\). The bounded case is NTD-01. Otherwise pass to \(D\to\infty\)
and assume (1). Choose \(S\) with \(S/(sD)\to\infty\), \(30S<K_s s\).
The relevant exponential scale is \(N=S/D\), so \(s=o(N)\),
\(\log S=o(N)\) and \(\delta_s S=o(N)\). Proceed on the same strip
\(\mathcal V\), tube and time interval as in NTD-01. We detail the changes
to the estimates.

On the whole truncated strip the initial derivative has size at most
\(C'|P_{-\epsilon}(a_0,b_0)|/s\), by Cauchy on circles of radius a
small multiple of \(s\). If perturbing the starting point for regularity,
use compact bounds on the smaller strip and preserve the same estimates
up to a fixed factor. To see that the two graphs are available before
this perturbation, on \(|v|\le 3D\) the initial weighted scattered
variation divided by the growing anchor is \(O(D/s)=o(1)\), while the
square-root ratio in the plane is \(1+O(D/s)\). At any zero in this
disk it follows first that \(|\Im v|=o(1)\), then that it is within
\(o(1)\) of a member of \((4\pi/k)\mathbb Z\). Rouché on fixed
small circles at those members, staying within the disk, gives a
simple zero at each such location, in particular at the marked root
and the companion. Use the same joint-graph argument as in NTD-01.

In the moving norm take \(\eta=\eta_0/D\) with \(0<\eta_0<k/2\) fixed.
The bounds are
\[
   \|W^{\pm1}\|\le e^{C\delta_s D/\eta_0},\quad
   \|K_0\|\le C\delta_s e^{C\delta_s D/\eta_0},\quad
   \|\Psi_\sigma\|\le C\delta_s e^{C\delta_s D/\eta_0}|P_\sigma(a,0)|.
\]
Indeed integration from the anchor costs \(D/\eta_0\) but in the
last two estimates it occurs only inside the operator exponential;
the inhomogeneous source is bounded before that integration. The
stopped stochastic error estimate is unchanged. For the growing sign
the initial normalized \(Z\) norm is \(O_{\eta_0}(1/s+\delta_s)\).
The moving Gronwall exponent \(\eta_0/D+O_{\eta_0}(\delta_s)\)
stays a fixed distance below \(k/2\). Thus the growing norm divided by
the moving growing plane stays \(O_{\eta_0}(1/s+\delta_s)\), including
after returning to \(H\). This estimate holds pointwise on the disk
of radius \(3D\) about the anchor up to a fixed factor \(e^{3\eta_0+1}\).
Integration on that disk costs
\(O_{\eta_0}(D/s+D\delta_s)=o(1)\) relative to the growing plane.
The moving companion is consequently tracked in one fixed small
circle about the initial lattice member \(d_{0,s}\), uniformly with
\(d(u)=d_{0,s}+o(1)\). Pass to \(d_{0,s}/D\to d_*\in\{-1,1\}\).

For the decaying sign the same proof yields
\[
          \sup_{u,t}|Z_{\epsilon,u}(t)|\le e^{o(N)} .
\]
Indeed the logarithm is bounded by
\(O(s)+C\eta_0 S/D+C_{\eta_0}\delta_s S+O(\log S)\), and one then
takes arbitrarily small fixed \(\eta_0>0\). On paths of length
\(O(S)\) the unweighted estimate (3) of NTD-01 costs
\(e^{O(\sqrt{\delta_s S})}=e^{o(N)}\). It follows that the argument
of §2 there gives \(\max_{[2S,3S]}|g|\ge e^{-o(N)}\): any loss
\(e^{-cN}\) would propagate on the same fixed rescaled subannulus
using the \(e^{o(N)}\) upper bound, and the radial entire field gives
the same contradiction. The decaying plane itself still contributes
only \(O(e^{-cS})\) on this portion.

In §3 there replace the real weight by
\(e^{-\alpha (u-u_c)^2/(SD)}\), take its weighted maximum \(M\)
at \(u_*\), and use
\[
 f_s(z)=\frac{\gamma_s}{M}
   e^{-\alpha(u_*+Dz-u_c)^2/(SD)}
       T_{u_*+D\Re z}\big(A(u_*+Dz)\big)
\]
on the square of half-width \(N/3\). Again \(u_*-u_c=o(S)\),
\(\log M=o(N)\). The right side of the \(\bar\partial\) estimate
is now
\[
      C D\delta_s
          \exp\{C\sqrt{D\delta_s(1+|\Im z|)}
                                +\alpha|\Im z|^2/N\}.
\]
The extra factor \(D\) is the real time derivative. The same damped
half-square formula therefore gives a compact limit \(f\) with
\(f(0)=1\), \(|f(x+iy)|\le e^{\eta'|y|}\) for a fixed
\(\eta'>\alpha\).

Finally put \(u=u_*+Dx\) and substitute \(v=Dw\) in the decaying
integral (9), dividing by \(D\). Formula (10) uses shifts \(Dw\)
and time differences \(O(D)\), costing \(O(D\delta_s)\) after
normalization by (6) and (3) there. The Gaussian ratios again tend
to one on compact rescaled disks. The short-path Volterra correction
also costs \(O(D\delta_s)\), since the length is \(O(D)\).
The limiting relation is
\(\int_0^{d_*} f(x-i\epsilon w)\,dw=0\). Its nonzero imaginary
period contradicts \(f(0)=1\) exactly as before. This proves (1)
is impossible.

Thus for any fixed interior band of heights of order \(s\), the count
of such high roots at these good fibers is \(o(s)\), even including
both local marks. For example on boundedly many disks of radius a
small fixed multiple of \(s\) covering the band, the marks can be
chosen separately and the imaginary coordinates on each disk differ
by \(O(1)\) by N142 (1). On each mark their minimum separation tends
to infinity, so projection on the real coordinate gives the count.
This does not bound the count by a fixed constant or force a second
root.
