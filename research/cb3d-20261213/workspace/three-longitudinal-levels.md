# An exact current bound on each closed longitudinal slice

## Statement

Let \(e\) be a fixed real unit vector and let \(0<a\le b\le c\) be three real longitudinal wave numbers. Suppose a smooth complex Helmholtz field \(U\), at any \(k>0\), vanishes on the boundary of a bounded open set \(W\) and is the restriction of a smooth field on its closure (the usual \(H^1_0\) and bounded first-derivative version suffices). On each interval of each line parallel to \(e\) inside \(W\), suppose its restriction is a complex linear combination of \(e^{iat},e^{ibt},e^{ict}\), where \(t=e\cdot x\). Coefficients can vary between lines and intervals. Then \(U=0\) on \(W\).

In particular a nonzero Herglotz field with angular source the sum of pushforwards of arbitrary tangential distributions on at most three strictly forward latitudes \(k\omega\cdot e=a,b,c>0\) cannot vanish on any complete bounded smooth wall. Tangential distributions here differentiate along their own latitude; derivatives across a latitude are outside the assertion. The original sound-soft far-field operator on that space of inputs is injective for every body. The same slice condition cannot hold for the nonzero Dirichlet comparison field of a distinct equal-data CB pair. C013's strict-hemisphere question allowed arbitrarily many longitudinal frequencies; this result addresses the stated three levels.

Four strictly positive frequencies already allow an exact zero-ended interval trace with **negative** integrated longitudinal current. This countertest is realized by the restriction of four genuine real-direction plane waves at the same wave number and does not produce a closed zero wall.

## Proof

For \(f(t)\) on an interval \([t_0,t_1]\) of length \(T>0\), define its longitudinal current integral by \(J(f)=\int_{t_0}^{t_1}\operatorname{Im}(\bar f f')\,dt\). If \(f(t_0)=f(t_1)=0\) and \(f\) is the indicated three-term combination, we claim
\[
                         J(f)\ \ge\ a\int_{t_0}^{t_1}|f|^2\,dt .    \tag{1}
\]
Translate the parameter and demodulate by \(e^{iat}\) to obtain \(g=A+B e^{i\beta t}+C e^{i\gamma t}\) for \(0\le t\le T\), with \(0\le\beta\le\gamma\). Equal frequencies combine. Demodulation subtracts \(a\|f\|_2^2\) from \(J\). If there is only one positive frequency in \(g\), the equality of its endpoint values either kills that term or makes it a periodic nonnegative Fourier mode. Otherwise \(0<\beta<\gamma\). The zero endpoint values imply
\[
 B(e^{i\beta T}-1)=-C(e^{i\gamma T}-1)=D .
\]
If \(D=0\), all terms present have nonnegative periodic frequencies, hence \(J(g)\ge0\). If \(D\ne0\), neither positive frequency is in the periodic frequency lattice. Let \(\nu_n=2\pi n/T\) and write \(g_n=T^{-1}\int_0^T g(t)e^{-i\nu_n t}\,dt\). For \(n\ne0\) direct integration gives
\[
  g_n=\frac{D}{iT}\,
         \frac{\gamma-\beta}{(\beta-\nu_n)(\gamma-\nu_n)}.
\]
Since \(|\beta-\nu_n|<\beta+\nu_n\) and \(|\gamma-\nu_n|<\gamma+\nu_n\) for \(n>0\), \(|g_n|>|g_{-n}|\). The periodic extension has \(H^1\) regularity because the values at the endpoints coincide. Parseval, pairing opposite Fourier modes, yields
\[
 J(g)=T\sum_{n>0}\nu_n(|g_n|^2-|g_{-n}|^2)\ge0 .
\]
This proves (1), including the case \(f=0\).

Apply (1) on the open component intervals of almost every vertical slice and integrate by Fubini. With the stated smoothness and zero boundary values the restrictions have zero endpoints; for \(H^1_0\) one can use approximation by compactly supported functions, or the continuous zero extension on each of these intervals. Absolute integrability follows from Cauchy–Schwarz. Thus \(\int_W \operatorname{Im}(\bar U\,\partial_eU)\ge a\int_W|U|^2\). For a Helmholtz solution with real \(k\), the current \(j=\operatorname{Im}(\bar U\nabla U)\) is divergence-free. Its integral in direction \(e\) on \(W\) is zero: test the weak Helmholtz equation with \((e\cdot x)U\in H^1_0(W)\) and take imaginary parts. The two identities force the result. An entire Herglotz field supported as stated separates along \(e\) by these three exponentials. A zero wall forces it to vanish inside the bounded material and hence everywhere by continuation, and Fourier injectivity for compact distributions then forces its angular input to be zero. If its scattered far field were zero, Rellich and the wall trace would give exactly such a zero wall. The comparison-cell consequence follows by restriction to any nonzero actual Dirichlet difference component in the usual Rellich comparison.

For the four-term obstruction take \(t\in[-1,1]\) and
\[
 G(t)=\tfrac18-\tfrac{\sqrt3}2+e^{i\pi t/6}
                         -\tfrac12e^{i\pi t/2}+\tfrac18e^{i\pi t}.
\]
At \(t=\pm1\) its real and imaginary parts both vanish. The constant term contributes zero to \(J(G)\) since \(\int G'=0\). For real coefficients \(r_i\) at the remaining frequencies \(\lambda_i=(\pi/6,\pi/2,\pi)\), the real quadratic form for \(J\) has matrix \((\lambda_i+\lambda_j)\operatorname{sinc}(\lambda_i-\lambda_j)\), with \(\operatorname{sinc}(x)=\sin(x)/x\) and value one at zero. The three off-diagonals in row order are \(\sqrt3,7/10,3\). Substitution of \((1,-1/2,1/8)\) yields
\[
 J(G)=\frac{59\pi}{96}-\sqrt3-\frac15 < -0.001 .
\]
For instance use \(\pi<3.1416,\ \sqrt3>1.7320\). Multiplication by \(e^{it/100000}\) gives four strictly positive frequencies while increasing \(J\) by at most \(18/100000\), since \(|G|<3\). The final current remains negative. At \(k=4\), each frequency \(0<\lambda<4\) so obtained is the component along \(e_3\) of the genuine real wave vector \((\sqrt{16-\lambda^2},0,\lambda)\). Using the displayed coefficients realizes precisely this trace on the third axis. Scaling spatial coordinates transports the sign and endpoints to every prescribed \(k>0\). Only a single interval has been tested in this example.
