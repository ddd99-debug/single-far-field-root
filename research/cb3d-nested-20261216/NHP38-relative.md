# NHP38-3. A single marked analytic variable gives first-order Haar moments in the relative phase

Use the exact notation of NHP38-2, including its choice of the sign of \(V\), symmetric levels, and the true terminal pair. There is a genuine nonvanishing holomorphic observable on the portion of the stopped normalization inside the temporary strip,
\[
       W=\frac{\psi(0) Q}{\sqrt{dh}\,\psi(X/h)\psi(Y/h)} .           \tag{1}
\]
In particular its square is independent of the determination of the radial mark. On a first short high contact its limiting phase is \(V\) with \(V^2=S/\zeta\). For all integers \(1\le j\le N^{0.005}\) and analytic disk tests \(\|B\|_\infty\le1\), the following errors tend to zero in mean absolute value over the level, uniformly by a common majorant:
\[
  \mathbb E_q[{\bf1}_H\sqrt{dh}\, V^j B(\zeta)]
         =\mathbf1_{j=1}\frac{r_0}{\psi(0)}B(0)+o(1).                \tag{2}
\]
At \(B=1\), conjugation gives the corresponding negative indices. Thus even the **relative angle** has a signed first moment whose nonzero limit is read at the original scale of the physical start. All fixed positive harmonics beyond the first vanish at this scale, without division by the contact mass. The constant moment is unspecified by (2).

## Proof

Keep the temporary lines \(|\Im X|=(1+\epsilon_N)h\) or \(|\Im Y|=(1+\epsilon_N)h\), \(\epsilon_N=N^{-0.01}\). Test on the genuine pair with
\[
  \sqrt{dh}\,W^j\big[B(z(X))+B(z(Y))-B(0)\big].                       \tag{3}
\]
Its initial value agrees with the right side of (2) to \(o(1)\), since \(dh=N^{1-o(1)}\) and the fixed compact starts have \(z=O(d)\). It is bounded for each fixed level and frequency up to the temporary stop. In fact (1) and \(|\psi(t)|^{-2}\le C/(1+|t|)\) there give
\[
          |W|^2\le
      \frac{C (|X|+d)(|Y|+d)}
           {d h (1+|X|/h)(1+|Y|/h)} .                              \tag{4}
\]
In particular the bound \(C h/d\) suffices at fixed level. At ordinary contacts use the radial access in the disk as in NHP38-2. This proves optional sampling for (3). We justify **uniform** deletion of the temporary line separately, since the fixed-level bound raised to the growing power would be insufficient.

Suppose a temporary line is first reached by \(Y\) with \(|Y|\le N^{1.1}\). By R2243, \(X\) is small there. Necessarily
\[
                            |z(X)|>1-N^{-2}.                        \tag{5}
\]
Indeed otherwise follow the radial path in the exterior disk from parameter radius \(C_0\ell\) to \(z(X)\), as in NDT28-area and NIB29-inverse. The initial point is in a fixed compact small annulus and the path stays in the fixed small disk for \(C_0\) large; if the endpoint precedes that radius it lies away from zero, contrary to escape. The length is \(O(1+\ell\log N)\) by N183. Both short anchors have modulus at most \(e^q+O(1)\) on the path. Apply the homogeneous gauge to the derivative of the weighted scattered profile on the two-turn cone \(1/4\le |t|\le 2N^{1.1}\), using the ordered integrations of NDT28-area §3. Its two-endpoint norm is bounded by \(\exp(CN^{0.55})\). The initial profile has the same logarithmic cost by R2243, and the inhomogeneous integral costs the indicated anchor times that bound times the path length. Integration in \(t\) costs only a polynomial factor. Consequently on both marks the weighted scattered modulus at \(Y,X\) is at most \(\exp(q+C N^{0.55}+C\log N)\). The actual joint zero, with the growing sign of the prescribed plane, requires log modulus at least
\[
 \tfrac12\log |Y-X| + k|\Im Y|/2-O(1)
                        \ge q+c N^{0.99},
\]
a contradiction. This proves (5), also with either projection reaching the line.

From (5) the smaller coordinate has modulus \(O(\ell)\) and
\[
  |W|^2
     =\left|\frac{\psi(0)^2}{\psi(X/h)^2}\,
              \frac{s(Y/h)+O(\ell/h)}{z(X)}\right|
                      \le 1+C\epsilon_N .
\]
Here we used \(d/z(Y)=Y+O(\ell)\). Thus \(|W|^j\le C\) uniformly for the indicated indices. A first line at modulus exceeding \(N^{1.1}\) has probability \(O(e^{-cN^{0.1}})\) by the strip estimate. Even (4) raised to the indicated powers costs at most \(\exp(CN^{0.005}\log N)\), which is absorbed. Combining with the line probability in NHP38-2 proves an \(o(1)\) bound on the entire temporary contribution to (3).

At a genuine low contact, \(|W|\le C/\sqrt h\) and \(\sqrt{dh}|W|^j\le C\sqrt d\). At a genuine high before the temporary stop, (1) gives \(|W|^2\le1+C\epsilon_N\) by the same estimate as for (5), now with \(|z(X)|=1\) if \(X\) contacts. The angular correction in brackets in (3) from \(B(z(y))-B(0)\) is \(O(d/|y|)\). Since on this part \(\sqrt{dh}|W|^j\le C\sqrt{d|y|}\) by \(|W|^{j-1}\le C\) and the definition, that correction costs \(o(1)\). Finally
\[
 |W-V|\le C\big(\ell/N+\min(1,|t-t_*|)\big)
\]
by NHP38-2 (5) at \(m=0\), including the new factor \(\psi(0)/\psi(x/h)=1+O(\ell/N)\). Boundedness of the powers and telescoping now give
\[
 \sqrt{dh}\,|W^j-V^j|\le
 C\sqrt N\left[j\ell/N+
                \left(\frac{j|q-p_j(y)|}{N}\right)^{0.503}\right],
\]
where the subscript on \(p\) here denotes the winning plane sign, independently of the power index. NHP38-1 gives an \(o(1)\) averaged error even at \(j=N^{0.005}\). The ideal terminal value on the deleted line event costs \(o(1)\) as before. This proves (2).

## Exact countertest of a shortcut from these moments

An abstract positive law can satisfy both NHP38-2 and (2) while its angular high location and its sign are deterministic over each angle. This tests only the algebra of the moment identities. For a real start with \(r_0>0\), take \(m\ge1\) integer, \(\zeta\) a circle parameter and put
\[
      V=\zeta^m,\qquad S=\zeta^{2m+1}.
\]
Use a subprobability on the high face of density
\[
       p+2 r_0 \cos(m\theta)/(\psi(0)\sqrt{dh})
\]
against Haar measure, with \(2 r_0/(\psi(0)\sqrt{dh})\le p\le 1/2\). Then \(V^2=S/\zeta\), the density is nonnegative and bounded by one, and all the moments (2) hold exactly without errors. Indeed the frequency of \(V^j\) is \(jm\) and only \(j=1\) sees the Fourier coefficient at \(-m\) when multiplied by analytic \(B\). For NHP38-2 the frequency of \(V S^a\) is \(m+(2m+1)a\), giving the claimed positive and negative moments. One may take \(p\to0\) sufficiently slowly. The \(S\) distribution on this submeasure is \(p\) times Haar, giving the usual harmonic bank law after the strip inverse on the circle. It even has weak angular independence as \(m\to\infty\) if \(p\sqrt{dh}\to\infty\), by trigonometric approximation.

This is not a construction of a joint PDE, low partners, or physical walls. The phase test and the weak strip law alone cannot exclude a conditional bias at the level of this countertest. A physical exclusion would need to constrain this bias, the low returns, or the way the actual phase function is produced by the true marked graph.
