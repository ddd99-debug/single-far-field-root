# A real-frequency logarithmic bandwidth bound for two strictly nested sound-soft bodies

## Statement

Let \(C,D\) satisfy all original three-dimensional CB conditions, with \(\bar C\subset D\), \(\bar D\) contained in a ball of radius \(R\), and \({\rm dist}(\bar C,\mathbb R^3\setminus D)\ge\delta>0\). Let \(s=\delta/R\). Write \(\mathcal C_\kappa(A)=-F_A(d;d,i\kappa)\) with the \(e^{ikr}/(4\pi r)\) convention and the unit plane in the fixed, arbitrary direction \(d\). Put \(B=B_R\), \(\eta_\kappa=\mathcal C_\kappa(B)/\kappa\), and \(\Delta F(k)=F_C(d;d,k)-F_D(d;d,k)\). Translation of the ball does not affect \(\eta_\kappa\).

There exists \(\rho(s)>0\), depending only on \(s\), which can be specified from two explicit smooth comparison configurations, such that simultaneously for every \(\kappa>0\) and every \(d\),
\[
 \mathcal C_\kappa(D)-\mathcal C_\kappa(C)\ \ge\ \rho(s)\mathcal C_\kappa(B),
 \qquad
 \int_0^\infty \frac{2\kappa}{\pi(k^2+\kappa^2)}
    \log^+\frac{k\,\eta_\kappa}{|\Delta F(k)|}\,dk
       \le \log\frac4{\rho(s)}.                                      \tag{1}
\]
Here \(\log^+ x=\max(0,\log x)\), with infinite value when the discrepancy vanishes. Fix the original prescribed \(k_0>0\). For every \(0<h\le1/2\), at least half of the ordinary length of
\(J=[(1-h)k_0,(1+h)k_0]\) consists of real frequencies satisfying
\[
 |\Delta F(k)|\ \ge\
 \frac{\mathcal C_{k_0}(B)}2
 \exp\!\left[-\frac{4\pi}{h}\log\frac4{\rho(s)}\right].               \tag{2}
\]
No regularity bound on the class of walls, genus bound, or resolvent bound uniform in the shapes is assumed. The individual walls are smooth. Exact agreement of a pair at the center frequency is compatible with (1)–(2).

## Proof

First control the positive imaginary-axis difference uniformly over all such pairs. Choose \(n\perp d\) of unit length and a maximizer \(y\in\bar C\) of \(n\cdot x\). All of \(\bar C\) lies in \(n\cdot(x-y)\le0\), within \(2R\) of \(y\). Use the closed ball \(P\) centered at \(y+\delta n/2\) of radius \(\delta/4\) and the closed ball \(L\) centered at \(y-L_0 n\) of radius \(L_0+\delta/8\), with \(L_0=16R^2/\delta\). Then \(P\subset D\) and \(\bar C\subset L\): for \(x\in\bar C\), \(|x-y+L_0 n|^2\le L_0^2+4R^2<(L_0+\delta/8)^2\). The projections of \(P,L\) onto \(d^\perp\) are disjoint, with gap at least \(\delta/8\) in the \(n\) direction.

For \(A\) a compact smooth material or a finite disjoint union, \(h_A=e^{\kappa d\cdot x}U_A(i\kappa,x)\) is the probability of never hitting \(\bar A\) for Brownian motion with drift \(-\kappa d\). This follows from the exterior Yukawa Dirichlet formula and constant-drift exponential change of measure as proved in the appended visible-wall argument. For a start outside all bodies,
\[
 h_C-h_D=\mathbb P(\hbox{hit }\bar D,\ \hbox{never hit }\bar C)
 \ \ge\ \mathbb P(\hbox{hit }P,\ \hbox{never hit }L)=h_L-h_{L\cup P}.
\]
The same path can be used for all events before killing. Taking starts \(x=rd\), multiplying by \(4\pi r\) and taking \(r\to\infty\) gives
\(\mathcal C_\kappa(D)-\mathcal C_\kappa(C)\ge g(\kappa)=\mathcal C_\kappa(L\cup P)-\mathcal C_\kappa(L)\). Indeed \(4\pi r(h_E-h_{E'})(rd)\) tends to \(F_E(d;d,i\kappa)-F_{E'}(d;d,i\kappa)\). Upper bounds \(\mathcal C_\kappa(C),\mathcal C_\kappa(D)\le\mathcal C_\kappa(B)\) follow by the same inclusion with the enclosing ball.

To see strict positivity of \(g\), the solution \(U_L-U_{L\cup P}\) has zero Dirichlet value on \(L\), strictly positive value on \(P\), and decays at infinity. \(U_L>0\) in its exterior by its escape formula or the strong maximum principle. The maximum principle on the connected exterior of the disjoint balls and comparison outside a large sphere with its positive radial decaying Yukawa solution give a strictly positive amplitude in every real observation direction. The identical static argument gives \(g(0)>0\) with the static exterior harmonic solution, where \(\mathcal C_0\) is Newtonian capacity. Scattering is continuous at every \(\kappa\ge0\). The flux projection limit gives \(g(\kappa)/\kappa\to2|\Pi_dP|=2\pi(\delta/4)^2\) and \(\mathcal C_\kappa(B)/\kappa\to2\pi R^2\), with the two projections disjoint. That proof applies verbatim to the finite disjoint union: compact smooth boundary charts, connected exterior and the single first hit over a regular projected value are its only geometric inputs. Translating both balls or rotating the orthonormal frame \((n,d)\) leaves the forward quantities unchanged. Scaling lengths by \(R\) scales \(F\) by \(R\) and sends \(\kappa\) to \(R\kappa\). Thus we may take \(\rho(s)=\inf_{\kappa\ge0}g(\kappa)/\mathcal C_\kappa(B)>0\): the quotient is continuous positive on the compactified half-line and depends only on \(s\) after scaling. For realizable \(s\), it is at most one.

For each body set \(H_A(z)=F_A(d;d,z)/z\). The appended dispersion proof gives \({\rm Im}\,H_A(z)>0\) for \({\rm Im}\,z>0\). Fix \(\eta=\eta_\kappa>0\) and introduce
\[
 S_A(z)=\frac{H_A(z)-i\eta}{H_A(z)+i\eta},\qquad
 T(z)=\tfrac12(S_C(z)-S_D(z)).
\]
They are analytic, \(|S_A|\le1,\ |T|\le1\). Writing \(b_A=\mathcal C_\kappa(A)/\kappa\in[0,\eta]\), direct substitution gives
\[
 |T(i\kappa)|=\frac{\eta(b_D-b_C)}{(b_D+\eta)(b_C+\eta)}
                 \ge \rho(s)/4 .
\]
The logarithmic submean inequality for a bounded analytic disk function, after the conformal map carrying \(i\kappa\) to zero, gives
\(\int_{\mathbb R}\kappa[\pi(t^2+\kappa^2)]^{-1}\log(1/|T(t)|)\,dt
\le\log(1/|T(i\kappa)|)\).
For example Jensen's inequality on smaller concentric circles followed by Fatou's lemma for the nonnegative logarithm proves it, including boundary zeros. On the real line away from zero, \({\rm Im}\,H_A\ge0\) gives
\(|T(k)|\le |H_C(k)-H_D(k)|/\eta=|\Delta F(k)|/(|k|\eta)\).
The latter magnitude ratio and the kernel are even by conjugation of the real-frequency outgoing problems. Taking the positive part in (1) is valid since \(|T|\le1\). This proves the integral bound.

On \(J\) with \(\kappa=k_0\), the weight \(2k_0/[\pi(k^2+k_0^2)]\) is at least \(1/(2\pi k_0)\). Therefore the mean of the logarithm on \(J\) is at most \((\pi/h)\log(4/\rho(s))\). Markov's inequality shows that on at least half the interval it is at most \((2\pi/h)\log(4/\rho(s))\). Using \(k\eta\ge\mathcal C_{k_0}(B)/2\) proves (2), with its slightly weaker displayed constant. All real frequencies in this estimate use only the forward component of the single direction \(d\) for the two fixed bodies. The comparison configuration is an auxiliary positive-frequency-parameter calculation in the upper half-plane.
